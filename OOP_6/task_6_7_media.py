"""Задача 6.7 — Media, Song, Podcast, Video, MediaQueue."""
import pytest


def _fmt(seconds):
    return f"{seconds // 60}:{seconds % 60:02d}"


class Media:
    """Медіа: назва та тривалість у секундах; play() і duration()."""

    def __init__(self, title, seconds):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("назва має бути непорожнім рядком")
        if not isinstance(seconds, int) or isinstance(seconds, bool) or seconds <= 0:
            raise ValueError("тривалість має бути додатним цілим (секунди)")
        self.title = title
        self._seconds = seconds

    def duration(self):
        return self._seconds

    def play(self):
        return f"Грає «{self.title}» ({_fmt(self._seconds)})"


class Song(Media):
    """Пісня виконавця."""

    def __init__(self, title, seconds, artist):
        super().__init__(title, seconds)
        if not isinstance(artist, str) or not artist.strip():
            raise ValueError("виконавець має бути непорожнім рядком")
        self.artist = artist

    def play(self):
        return f"♪ {self.artist} — {super().play()}"


class Podcast(Media):
    """Епізод подкасту."""

    def __init__(self, title, seconds, host):
        super().__init__(title, seconds)
        if not isinstance(host, str) or not host.strip():
            raise ValueError("ведучий має бути непорожнім рядком")
        self.host = host

    def play(self):
        return f"🎙 Ведучий {self.host}: {super().play()}"


class Video(Media):
    """Відео з роздільною здатністю."""

    def __init__(self, title, seconds, resolution="1080p"):
        super().__init__(title, seconds)
        if not isinstance(resolution, str) or not resolution.strip():
            raise ValueError("роздільна здатність має бути непорожнім рядком")
        self.resolution = resolution

    def play(self):
        return f"▶ [{self.resolution}] {super().play()}"


class MediaQueue:
    """Черга медіа: загальна тривалість і відтворення по черзі."""

    def __init__(self):
        self._items = []

    def add(self, media):
        if not isinstance(media, Media):
            raise TypeError("очікується Media")
        self._items.append(media)

    def __len__(self):
        return len(self._items)

    def total_duration(self):
        return sum(m.duration() for m in self._items)

    def play_all(self):
        return [m.play() for m in self._items]


if __name__ == "__main__":
    q = MediaQueue()
    q.add(Song("Shape of You", 233, "Ed Sheeran"))
    q.add(Podcast("Епізод 12", 1800, "Андрій"))
    q.add(Video("Трейлер", 150))
    print("\n".join(q.play_all()))
    print("Разом, с:", q.total_duration())


# ---------------------------- тести ----------------------------

def test_play_each_type():
    assert Song("S", 65, "Art").play() == "♪ Art — Грає «S» (1:05)"
    assert Podcast("P", 3600, "Host").play() == "🎙 Ведучий Host: Грає «P» (60:00)"
    assert Video("V", 59, "4K").play() == "▶ [4K] Грає «V» (0:59)"
    assert Media("M", 1).play() == "Грає «M» (0:01)"


def test_queue_total_and_play_all():
    q = MediaQueue()
    q.add(Song("S", 100, "A"))
    q.add(Podcast("P", 200, "H"))
    q.add(Video("V", 300))
    assert q.total_duration() == 600
    assert len(q) == 3
    played = q.play_all()
    assert len(played) == 3 and played[0].startswith("♪") and played[2].startswith("▶")


def test_empty_queue():
    q = MediaQueue()
    assert q.total_duration() == 0
    assert q.play_all() == []
    assert len(q) == 0


def test_isinstance():
    assert all(isinstance(m, Media) for m in (Song("S", 1, "A"), Podcast("P", 1, "H"), Video("V", 1)))
    assert not isinstance(Song("S", 1, "A"), Video)


def test_queue_rejects_non_media():
    q = MediaQueue()
    with pytest.raises(TypeError):
        q.add("не медіа")
    with pytest.raises(TypeError):
        q.add(None)
    assert len(q) == 0


@pytest.mark.parametrize("args", [("", 10), ("T", 0), ("T", -5), ("T", 1.5), ("T", "10"), ("T", True), (None, 10)])
def test_invalid_media(args):
    with pytest.raises(ValueError):
        Media(*args)


def test_invalid_extra_fields():
    with pytest.raises(ValueError):
        Song("S", 10, "")
    with pytest.raises(ValueError):
        Podcast("P", 10, None)
    with pytest.raises(ValueError):
        Video("V", 10, "")
    with pytest.raises(ValueError):
        Song("", 10, "A")  # помилка від конструктора предка
