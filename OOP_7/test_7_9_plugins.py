"""Tests for task 7.9."""
import pytest

from task_7_9_plugins import (
    ExclaimPlugin, Plugin, PluginManager, StripPlugin, UpperPlugin,
)


def test_abstract_plugin_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Plugin()


def test_plugin_without_name_stays_abstract():
    class Nameless(Plugin):
        def run(self, data):
            return data

    with pytest.raises(TypeError):
        Nameless()


def test_plugins_run_in_registration_order():
    manager = PluginManager()
    manager.register(StripPlugin)
    manager.register(UpperPlugin)
    manager.register(ExclaimPlugin)
    assert manager.names == ["strip", "upper", "exclaim"]
    assert manager.run_all("  hi ") == "HI!"


def test_order_changes_the_result():
    manager = PluginManager()
    manager.register(ExclaimPlugin)
    manager.register(StripPlugin)
    assert manager.run_all("  hi ") == "hi !"


def test_empty_manager_returns_data_unchanged():
    assert PluginManager().run_all("same") == "same"


@pytest.mark.parametrize("bad", [str, 5, None, UpperPlugin(), "UpperPlugin"])
def test_register_rejects_non_plugin_classes(bad):
    manager = PluginManager()
    with pytest.raises(TypeError):
        manager.register(bad)
    assert manager.names == []


def test_register_rejects_the_abstract_base():
    manager = PluginManager()
    with pytest.raises(TypeError):
        manager.register(Plugin)
    assert manager.names == []
