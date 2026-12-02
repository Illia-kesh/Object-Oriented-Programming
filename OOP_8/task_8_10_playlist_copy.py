"""Task 8.10: a Playlist holds Song objects; shallow vs deep copy."""
import copy


def _require_text(value, name):
    """Raise ValueError unless `value` is a non-empty string."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


class Song:
    """A song with a mutable title (that is what makes copying matter)."""

    def __init__(self, title, artist):
        _require_text(title, "title")
        _require_text(artist, "artist")
        self._title = title
        self.artist = artist

    @property
    def title(self):
        """The song title."""
        return self._title

    @title.setter
    def title(self, value):
        _require_text(value, "title")
        self._title = value

    def __repr__(self):
        return f"Song({self._title!r}, {self.artist!r})"


class Playlist:
    """An ordered list of songs.

    Relationship: aggregation. Song objects are created outside and are
    only referenced by the playlist.
    """

    def __init__(self, name, songs=()):
        _require_text(name, "name")
        self.name = name
        self._songs = []
        for song in songs:
            self.add(song)

    @property
    def songs(self):
        """The songs as a read-only tuple."""
        return tuple(self._songs)

    def add(self, song):
        """Append a Song."""
        if not isinstance(song, Song):
            raise TypeError("expected a Song")
        self._songs.append(song)

    def shallow_copy(self):
        """New playlist with a new list but the SAME Song objects."""
        return Playlist(self.name, self._songs)

    def deep_copy(self):
        """New playlist with independent copies of every Song."""
        return Playlist(self.name, (copy.deepcopy(s) for s in self._songs))


def main():
    """Rename a song through a shallow copy, then through a deep copy."""
    original = Playlist("Road trip", [Song("Intro", "Band")])
    original.shallow_copy().songs[0].title = "Via shallow copy"
    print(original.songs[0].title)
    original.deep_copy().songs[0].title = "Via deep copy"
    print(original.songs[0].title)


if __name__ == "__main__":
    main()
