"""Tests for task 7.5."""
import pytest

from task_7_5_drawable import Circle, Drawable, Label, Rock, render_all


def test_protocol_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Drawable()


def test_classes_conform_without_inheriting():
    assert isinstance(Circle(1), Drawable)
    assert isinstance(Label("x"), Drawable)
    assert Drawable not in Circle.__mro__
    assert Drawable not in Label.__mro__


def test_class_without_draw_does_not_conform():
    assert not isinstance(Rock(), Drawable)


def test_render_all_draws_only_drawables():
    items = [Circle(2), Rock(), Label("Hi"), 42, "text"]
    assert render_all(items) == ["Circle(r=2)", "Label: Hi"]


def test_render_all_edge_cases():
    assert render_all([]) == []
    assert render_all([Rock(), None]) == []


def test_any_object_with_draw_works():
    class Square:
        def draw(self):
            return "Square"

    assert render_all([Square()]) == ["Square"]


def test_invalid_arguments():
    with pytest.raises(ValueError):
        Circle(0)
    with pytest.raises(ValueError):
        Label("")
