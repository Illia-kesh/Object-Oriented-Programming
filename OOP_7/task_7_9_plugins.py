"""Task 7.9: a plugin system built on an abstract Plugin class."""
from abc import ABC, abstractmethod


class Plugin(ABC):
    """Abstract plugin: has a name and transforms data in run()."""

    @property
    @abstractmethod
    def name(self):
        """Short, human-readable plugin name."""

    @abstractmethod
    def run(self, data):
        """Return the transformed data."""


class StripPlugin(Plugin):
    """Removes whitespace around the text."""

    name = "strip"

    def run(self, data):
        return data.strip()


class UpperPlugin(Plugin):
    """Converts the text to upper case."""

    name = "upper"

    def run(self, data):
        return data.upper()


class ExclaimPlugin(Plugin):
    """Adds an exclamation mark."""

    name = "exclaim"

    def run(self, data):
        return data + "!"


class PluginManager:
    """Keeps plugin instances and runs them in registration order."""

    def __init__(self):
        self._plugins = []

    @property
    def names(self):
        """Names of the registered plugins, in order."""
        return [plugin.name for plugin in self._plugins]

    def register(self, plugin_class):
        """Accept only Plugin subclasses (the class, not an instance)."""
        is_plugin_class = (
            isinstance(plugin_class, type)
            and issubclass(plugin_class, Plugin)
        )
        if not is_plugin_class:
            raise TypeError("plugin_class must be a subclass of Plugin")
        self._plugins.append(plugin_class())  # abstract ones fail here

    def run_all(self, data):
        """Feed the output of each plugin into the next one."""
        for plugin in self._plugins:
            data = plugin.run(data)
        return data


def main():
    """Register plugins and run them over a string."""
    manager = PluginManager()
    for plugin_class in (StripPlugin, UpperPlugin, ExclaimPlugin):
        manager.register(plugin_class)
    print(manager.names)
    print(manager.run_all("  hello "))


if __name__ == "__main__":
    main()
