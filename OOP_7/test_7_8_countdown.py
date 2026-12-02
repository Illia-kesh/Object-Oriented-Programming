"""Tests for task 7.8."""
from collections.abc import Sequence

import pytest

from task_7_8_countdown import Countdown


def test_incomplete_sequence_cannot_be_instantiated():
    class OnlyLen(Sequence):
        def __len__(self):
            return 0

    with pytest.raises(TypeError):
        OnlyLen()


def test_values_length_and_indexing():
    countdown = Countdown(3)
    assert len(countdown) == 3
    assert [countdown[0], countdown[1], countdown[2]] == [3, 2, 1]
    assert countdown[-1] == 1


def test_out_of_range_index():
    with pytest.raises(IndexError):
        Countdown(3)[3]
    with pytest.raises(IndexError):
        Countdown(0)[0]


def test_slices_return_lists():
    countdown = Countdown(5)
    assert countdown[1:3] == [4, 3]
    assert countdown[::-1] == [1, 2, 3, 4, 5]


def test_iteration_is_free_and_repeatable():
    countdown = Countdown(3)
    assert list(countdown) == [3, 2, 1]
    assert list(countdown) == [3, 2, 1]
    assert list(reversed(countdown)) == [1, 2, 3]


def test_contains_index_and_count_are_free():
    countdown = Countdown(5)
    assert 3 in countdown
    assert 9 not in countdown
    assert countdown.index(2) == 3
    assert countdown.count(4) == 1
    with pytest.raises(ValueError):
        countdown.index(99)


def test_only_two_methods_are_written_by_hand():
    own_methods = {"__len__", "__getitem__"}
    inherited = {"__iter__", "__contains__", "__reversed__",
                 "index", "count"}
    assert own_methods <= set(vars(Countdown))
    assert not inherited & set(vars(Countdown))
    assert isinstance(Countdown(1), Sequence)


def test_empty_countdown():
    assert list(Countdown(0)) == []
    assert len(Countdown(0)) == 0


@pytest.mark.parametrize("bad", [-1, 1.5, "3", None, True])
def test_invalid_n(bad):
    with pytest.raises(ValueError):
        Countdown(bad)
