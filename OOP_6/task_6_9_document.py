"""Задача 6.9 — Document: один набір елементів, різні формати виводу."""
import html

import pytest


def _check_text(value, what):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{what} має бути непорожнім рядком")


class Heading:
    """Елемент-заголовок (рівень 1–6)."""

    def __init__(self, text, level=1):
        _check_text(text, "заголовок")
        if not isinstance(level, int) or isinstance(level, bool) or not 1 <= level <= 6:
            raise ValueError("рівень має бути цілим від 1 до 6")
        self.text, self.level = text, level

    def accept(self, doc):
        return doc.heading(self)


class Paragraph:
    """Елемент-абзац."""

    def __init__(self, text):
        _check_text(text, "абзац")
        self.text = text

    def accept(self, doc):
        return doc.paragraph(self)


class BulletList:
    """Елемент-маркований список."""

    def __init__(self, items):
        if isinstance(items, str) or not items:
            raise ValueError("список має містити хоча б один пункт")
        for it in items:
            _check_text(it, "пункт списку")
        self.items = list(items)

    def accept(self, doc):
        return doc.bullet_list(self)


class Document:
    """Базовий документ: render() викликає у кожного елемента потрібний метод формату."""

    SEPARATOR = "\n\n"

    def render(self, elements):
        return self.SEPARATOR.join(el.accept(self) for el in elements)

    def heading(self, el):
        raise NotImplementedError

    def paragraph(self, el):
        raise NotImplementedError

    def bullet_list(self, el):
        raise NotImplementedError


class PlainText(Document):
    """Звичайний текст."""

    def heading(self, el):
        line = "=" if el.level == 1 else "-"
        return f"{el.text.upper()}\n{line * len(el.text)}"

    def paragraph(self, el):
        return el.text

    def bullet_list(self, el):
        return "\n".join(f"* {it}" for it in el.items)


class Markdown(Document):
    """Markdown."""

    def heading(self, el):
        return f"{'#' * el.level} {el.text}"

    def paragraph(self, el):
        return el.text

    def bullet_list(self, el):
        return "\n".join(f"- {it}" for it in el.items)


class Html(Document):
    """HTML (текст екранується)."""

    SEPARATOR = "\n"

    def heading(self, el):
        return f"<h{el.level}>{html.escape(el.text)}</h{el.level}>"

    def paragraph(self, el):
        return f"<p>{html.escape(el.text)}</p>"

    def bullet_list(self, el):
        lis = "".join(f"<li>{html.escape(it)}</li>" for it in el.items)
        return f"<ul>{lis}</ul>"


SAMPLE = [Heading("Покупки"), Paragraph("Що купити до свята:"), BulletList(["хліб", "молоко"])]

if __name__ == "__main__":
    for doc in (PlainText(), Markdown(), Html()):
        print(f"--- {type(doc).__name__} ---")
        print(doc.render(SAMPLE))


# ---------------------------- тести ----------------------------

def test_plain_text():
    assert PlainText().render(SAMPLE) == (
        "ПОКУПКИ\n=======\n\nЩо купити до свята:\n\n* хліб\n* молоко"
    )


def test_markdown():
    assert Markdown().render(SAMPLE) == "# Покупки\n\nЩо купити до свята:\n\n- хліб\n- молоко"
    assert Markdown().render([Heading("Підрозділ", 3)]) == "### Підрозділ"


def test_html():
    assert Html().render(SAMPLE) == (
        "<h1>Покупки</h1>\n<p>Що купити до свята:</p>\n<ul><li>хліб</li><li>молоко</li></ul>"
    )


def test_html_escapes():
    out = Html().render([Paragraph("<b>1 & 2</b>")])
    assert out == "<p>&lt;b&gt;1 &amp; 2&lt;/b&gt;</p>"


def test_same_elements_different_formats():
    outputs = {type(d).__name__: d.render(SAMPLE) for d in (PlainText(), Markdown(), Html())}
    assert len(set(outputs.values())) == 3
    assert all(isinstance(d, Document) for d in (PlainText(), Markdown(), Html()))


def test_empty_elements():
    for doc in (PlainText(), Markdown(), Html()):
        assert doc.render([]) == ""


def test_base_is_abstract():
    with pytest.raises(NotImplementedError):
        Document().render([Paragraph("x")])


@pytest.mark.parametrize("make", [
    lambda: Heading(""), lambda: Heading("T", 0), lambda: Heading("T", 7), lambda: Heading("T", True),
    lambda: Paragraph(""), lambda: Paragraph(None),
    lambda: BulletList([]), lambda: BulletList("abc"), lambda: BulletList(["ok", ""]),
])
def test_invalid_elements(make):
    with pytest.raises(ValueError):
        make()
