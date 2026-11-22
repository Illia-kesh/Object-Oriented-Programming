"""Задача 6.5 — форматувальники тексту та Pipeline."""
import re

import pytest


class TextFormatter:
    """Базовий форматувальник: format() перевіряє тип і викликає _apply()."""

    def format(self, s):
        if not isinstance(s, str):
            raise TypeError("очікується рядок")
        return self._apply(s)

    def _apply(self, s):
        raise NotImplementedError


class UpperFormatter(TextFormatter):
    """Робить літери великими."""

    def _apply(self, s):
        return s.upper()


class ReverseFormatter(TextFormatter):
    """Перевертає рядок."""

    def _apply(self, s):
        return s[::-1]


class TrimFormatter(TextFormatter):
    """Прибирає пробіли по краях."""

    def _apply(self, s):
        return s.strip()


class CensorFormatter(TextFormatter):
    """Замінює заборонені слова (цілі слова, без урахування регістру) зірочками."""

    def __init__(self, words):
        if isinstance(words, str) or not all(isinstance(w, str) and w for w in words):
            raise ValueError("words має бути набором непорожніх рядків")
        words = list(words)
        self.words = words
        self._pattern = (
            re.compile(r"\b(?:" + "|".join(re.escape(w) for w in words) + r")\b",
                       re.IGNORECASE)
            if words else None
        )

    def _apply(self, s):
        if self._pattern is None:
            return s
        return self._pattern.sub(lambda m: "*" * len(m.group()), s)


class Pipeline(TextFormatter):
    """Послідовно застосовує форматувальники (сам теж є форматувальником)."""

    def __init__(self, *formatters):
        if not all(isinstance(f, TextFormatter) for f in formatters):
            raise TypeError("усі елементи мають бути TextFormatter")
        self.formatters = list(formatters)

    def _apply(self, s):
        for f in self.formatters:
            s = f.format(s)
        return s


if __name__ == "__main__":
    p = Pipeline(TrimFormatter(), CensorFormatter(["дурак"]), UpperFormatter(), ReverseFormatter())
    print(p.format("   ти дурак!  "))


# ---------------------------- тести ----------------------------

def test_single_formatters():
    assert UpperFormatter().format("abc") == "ABC"
    assert ReverseFormatter().format("abc") == "cba"
    assert TrimFormatter().format("  abc \n") == "abc"
    assert CensorFormatter(["bad"]).format("a bad word") == "a *** word"


def test_censor_details():
    c = CensorFormatter(["bad", "ugly"])
    assert c.format("Bad and UGLY") == "*** and ****"
    assert c.format("badge") == "badge"        # лише цілі слова
    assert c.format("") == ""
    assert CensorFormatter([]).format("anything") == "anything"
    assert CensorFormatter(["a.b"]).format("a.b axb") == "*** axb"  # спецсимволи екрануються


def test_pipeline_order_matters():
    p1 = Pipeline(TrimFormatter(), UpperFormatter(), ReverseFormatter())
    assert p1.format("  abc ") == "CBA"
    p2 = Pipeline(CensorFormatter(["bad"]), UpperFormatter())
    assert p2.format("so bad") == "SO ***"
    assert Pipeline().format("same") == "same"  # порожній конвеєр


def test_pipeline_nested_and_isinstance():
    inner = Pipeline(UpperFormatter())
    outer = Pipeline(TrimFormatter(), inner, ReverseFormatter())
    assert outer.format(" ab ") == "BA"
    assert isinstance(outer, TextFormatter)


def test_polymorphic_list():
    fs = [UpperFormatter(), ReverseFormatter(), TrimFormatter()]
    assert [f.format(" ab ") for f in fs] == [" AB ", " ba ", "ab"]


def test_invalid_input():
    with pytest.raises(TypeError):
        UpperFormatter().format(5)
    with pytest.raises(TypeError):
        Pipeline(UpperFormatter()).format(None)
    with pytest.raises(TypeError):
        Pipeline(UpperFormatter(), "не форматувальник")
    with pytest.raises(ValueError):
        CensorFormatter("bad")        # рядок замість набору слів
    with pytest.raises(ValueError):
        CensorFormatter(["ok", ""])
    with pytest.raises(ValueError):
        CensorFormatter([1, 2])
