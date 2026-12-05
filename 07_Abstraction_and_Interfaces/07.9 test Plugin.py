import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "07.9 Plugin.py"

специфікація = importlib.util.spec_from_file_location(
    "plugin_module", шлях
)

модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Plugin = модуль.Plugin
UpperPlugin = модуль.UpperPlugin
ReversePlugin = модуль.ReversePlugin
PluginManager = модуль.PluginManager


class TestPlugin(unittest.TestCase):

    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Plugin()

    def test_upper_plugin(self):
        plugin = UpperPlugin()

        self.assertEqual(plugin.run("hello"), "HELLO")
        self.assertEqual(plugin.name, "UpperPlugin")

    def test_reverse_plugin(self):
        plugin = ReversePlugin()

        self.assertEqual(plugin.run("hello"), "olleh")

    def test_run_all(self):
        manager = PluginManager()

        manager.register(UpperPlugin)
        manager.register(ReversePlugin)

        self.assertEqual(manager.run_all("hello"), "OLLEH")

    def test_invalid_plugin(self):
        manager = PluginManager()

        with self.assertRaises(TypeError):
            manager.register(str)

    def test_empty_manager(self):
        manager = PluginManager()

        self.assertEqual(manager.run_all("hello"), "hello")


if __name__ == "__main__":
    unittest.main()
