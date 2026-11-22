"""Задача 6.2 — система сповіщень."""
import pytest


class Notifier:
    """Базовий сповіщувач: send() перевіряє дані й викликає _deliver() нащадка."""

    def send(self, to, text):
        if not isinstance(to, str) or not to.strip():
            raise ValueError("адресат має бути непорожнім рядком")
        if not isinstance(text, str) or not text:
            raise ValueError("текст має бути непорожнім рядком")
        return self._deliver(to, text)

    def _deliver(self, to, text):
        raise NotImplementedError


class EmailNotifier(Notifier):
    """Надсилає лист."""

    def _deliver(self, to, text):
        return f"[Email → {to}] {text}"


class SmsNotifier(Notifier):
    """Надсилає SMS: текст обрізається до 20 символів."""

    MAX_LEN = 20

    def _deliver(self, to, text):
        return f"[SMS → {to}] {text[:self.MAX_LEN]}"


class PushNotifier(Notifier):
    """Надсилає push-сповіщення."""

    def _deliver(self, to, text):
        return f"[Push → {to}] {text}"


def broadcast(notifiers, to, text):
    """Надсилає повідомлення через усі сповіщувачі; повертає список надісланого."""
    return [n.send(to, text) for n in notifiers]


if __name__ == "__main__":
    team = [EmailNotifier(), SmsNotifier(), PushNotifier()]
    for line in broadcast(team, "olena", "Ваше замовлення №42 готове до видачі"):
        print(line)


# ---------------------------- тести ----------------------------

def test_each_notifier():
    assert EmailNotifier().send("a@b.c", "Привіт") == "[Email → a@b.c] Привіт"
    assert PushNotifier().send("u1", "Hi") == "[Push → u1] Hi"
    assert SmsNotifier().send("+380", "Hi") == "[SMS → +380] Hi"


def test_sms_truncates_at_boundary():
    exactly_20 = "x" * 20
    assert SmsNotifier().send("n", exactly_20).endswith(exactly_20)
    assert SmsNotifier().send("n", "x" * 21).endswith("x" * 20)
    assert not SmsNotifier().send("n", "x" * 25).endswith("x" * 21)


def test_broadcast():
    notifiers = [EmailNotifier(), SmsNotifier(), PushNotifier()]
    result = broadcast(notifiers, "olena", "a" * 30)
    assert len(result) == 3
    assert result[0].endswith("a" * 30)      # email — без обрізання
    assert result[1].endswith("a" * 20) and not result[1].endswith("a" * 21)
    assert result[2].startswith("[Push")
    assert broadcast([], "olena", "x") == []


def test_isinstance():
    assert all(isinstance(n, Notifier) for n in (EmailNotifier(), SmsNotifier(), PushNotifier()))


@pytest.mark.parametrize("to, text", [("", "x"), ("  ", "x"), (None, "x"), ("a", ""), ("a", None), ("a", 5)])
def test_invalid_input(to, text):
    with pytest.raises(ValueError):
        EmailNotifier().send(to, text)
    with pytest.raises(ValueError):
        broadcast([SmsNotifier()], to, text)


def test_base_is_abstract():
    with pytest.raises(NotImplementedError):
        Notifier().send("a", "b")
