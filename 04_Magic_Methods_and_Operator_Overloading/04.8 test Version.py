import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "04.8 Version.py"
специфікація = importlib.util.spec_from_file_location("version_module", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Version = модуль.Version


class TestVersion(unittest.TestCase):

    def test_comparison(self):
        a = Version("1.2.10")
        b = Version("1.2.9")

        self.assertTrue(a > b)
        self.assertTrue(b < a)

    def test_equal(self):
        a = Version("1.2")
        b = Version("1.2.0")

        self.assertEqual(a, b)
        self.assertEqual(hash(a), hash(b))

    def test_sorting(self):
        versions = [
            Version("1.2.10"),
            Version("1.1.5"),
            Version("1.2.9")
        ]

        result = sorted(versions)

        self.assertEqual(
            [str(v) for v in result],
            ["1.1.5", "1.2.9", "1.2.10"]
        )

    def test_invalid_version(self):
        with self.assertRaises(ValueError):
            Version("1.x.2")


if __name__ == "__main__":
    unittest.main()
