"""Tests for task 12.3."""
from task_12_3_controller import TodoController, run_ui
from task_12_3_todo import TodoList


def make_controller():
    return TodoController(TodoList())


def test_add_done_and_list():
    controller = make_controller()
    assert controller.handle("add buy milk") == "added: buy milk"
    controller.handle("add write code")
    assert controller.handle("done 1") == "done: buy milk"
    assert controller.handle("list") == (
        "1. [x] buy milk\n2. [ ] write code")


def test_empty_list():
    assert make_controller().handle("list") == "(empty)"


def test_errors_become_text_replies():
    controller = make_controller()
    assert controller.handle("fly").startswith("error: unknown")
    assert controller.handle("add").startswith("error:")
    assert controller.handle("done x").startswith("error:")
    assert controller.handle("done 5").startswith("error:")


def test_ui_is_thin_and_only_forwards():
    output = []
    run_ui(make_controller(), ["add a", "list"], write=output.append)
    assert output == ["added: a", "1. [ ] a"]


def test_model_has_no_ui_code():
    todo = TodoList()
    todo.add("a")
    assert todo.items() == (("a", False),)
    assert not hasattr(todo, "handle")
