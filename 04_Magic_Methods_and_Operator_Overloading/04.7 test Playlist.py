import unittest
import importlib.util
from pathlib import Path

шлях = Path(__file__).parent / "04.7 Playlist.py"
специфікація = importlib.util.spec_from_file_location("playlist_module", шлях)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Playlist = модуль.Playlist


class TestPlaylist(unittest.TestCase):

    def test_length_and_access(self):
        playlist = Playlist(["A", "B", "C"])

        self.assertEqual(len(playlist), 3)
        self.assertEqual(playlist[0], "A")
        self.assertEqual(playlist[1:], Playlist(["B", "C"]))

    def test_addition(self):
        a = Playlist(["A"])
        b = Playlist(["B"])

        result = a + b

        self.assertEqual(result, Playlist(["A", "B"]))
        self.assertEqual(a, Playlist(["A"]))

    def test_add_song(self):
        playlist = Playlist(["A"])

        playlist += "B"

        self.assertEqual(len(playlist), 2)
        self.assertIn("B", playlist)

    def test_iteration_and_bool(self):
        playlist = Playlist(["A", "B"])

        self.assertTrue(bool(playlist))
        self.assertEqual(list(playlist), ["A", "B"])
        self.assertFalse(bool(Playlist()))


if __name__ == "__main__":
    unittest.main()
