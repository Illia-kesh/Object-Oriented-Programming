"""Tests for task 8.10."""
import pytest

from task_8_10_playlist_copy import Playlist, Song


@pytest.fixture
def original():
    return Playlist("Trip", [Song("Intro", "Band A"), Song("Outro", "Band B")])


def test_shallow_copy_shares_the_songs(original):
    shallow = original.shallow_copy()
    assert shallow is not original
    assert shallow.songs[0] is original.songs[0]


def test_renaming_via_a_shallow_copy_changes_the_original(original):
    shallow = original.shallow_copy()
    shallow.songs[0].title = "Renamed"
    assert original.songs[0].title == "Renamed"


def test_renaming_via_a_deep_copy_leaves_the_original(original):
    deep = original.deep_copy()
    deep.songs[0].title = "Renamed"
    assert original.songs[0].title == "Intro"
    assert deep.songs[0].title == "Renamed"


def test_deep_copy_has_equal_but_distinct_songs(original):
    deep = original.deep_copy()
    assert deep.songs[0] is not original.songs[0]
    assert [s.title for s in deep.songs] == ["Intro", "Outro"]
    assert deep.name == original.name


def test_adding_to_a_copy_never_changes_the_original(original):
    for duplicate in (original.shallow_copy(), original.deep_copy()):
        duplicate.add(Song("Bonus", "Band C"))
        assert len(duplicate.songs) == 3
    assert len(original.songs) == 2


def test_copy_of_an_empty_playlist():
    empty = Playlist("Empty")
    assert empty.shallow_copy().songs == ()
    assert empty.deep_copy().songs == ()


def test_invalid_input(original):
    with pytest.raises(TypeError):
        original.add("not a song")
    with pytest.raises(ValueError):
        Song("", "Band")
    with pytest.raises(ValueError):
        original.songs[0].title = ""
    with pytest.raises(ValueError):
        Playlist("")
