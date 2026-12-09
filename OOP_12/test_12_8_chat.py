"""Tests for task 12.8."""
import pytest

from task_12_8_room import ChatRoom
from task_12_8_user import ChatUser


@pytest.fixture
def chat():
    room = ChatRoom()
    ann, bob, eve = ChatUser("Ann"), ChatUser("Bob"), ChatUser("Eve")
    for user in (ann, bob, eve):
        room.join(user)
    return room, ann, bob, eve


def test_message_goes_to_everybody_but_the_sender(chat):
    _, ann, bob, eve = chat
    ann.say("hi")
    assert bob.inbox() == (("Ann", "hi"),)
    assert eve.inbox() == (("Ann", "hi"),)
    assert ann.inbox() == ()


def test_after_leave_no_messages_arrive(chat):
    room, ann, bob, eve = chat
    room.leave(bob)
    ann.say("hi")
    assert bob.inbox() == ()
    assert len(eve.inbox()) == 1


def test_say_outside_the_room_is_a_runtime_error(chat):
    room, ann, bob, _ = chat
    room.leave(ann)
    with pytest.raises(RuntimeError):
        ann.say("anyone?")
    with pytest.raises(RuntimeError):
        ChatUser("Zed").say("hello")


def test_users_hold_no_references_to_each_other(chat):
    _, ann, bob, _ = chat
    assert bob not in vars(ann).values()
    assert not any(isinstance(v, ChatUser) for v in vars(ann).values())


def test_invalid_join_and_leave(chat):
    room, ann, _, _ = chat
    with pytest.raises(ValueError):
        room.join(ann)
    with pytest.raises(ValueError):
        room.join("Ann")
    with pytest.raises(ValueError):
        room.leave(ChatUser("Nobody"))


def test_inbox_is_immutable(chat):
    _, ann, bob, _ = chat
    ann.say("hi")
    with pytest.raises(AttributeError):
        bob.inbox().append(("x", "y"))
