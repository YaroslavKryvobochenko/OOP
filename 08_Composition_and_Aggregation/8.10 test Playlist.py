import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "08.10 Playlist.py"

специфікація = importlib.util.spec_from_file_location(
    "playlist_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Song = модуль.Song
Playlist = модуль.Playlist


class TestPlaylist(unittest.TestCase):

    def setUp(self):
        self.playlist = Playlist()
        self.playlist.add(Song("Перша пісня"))
        self.playlist.add(Song("Друга пісня"))

    def test_add_song(self):
        self.assertEqual(len(self.playlist.songs()), 2)

    def test_shallow_copy(self):
        copied = self.playlist.shallow_copy()

        copied.songs()[0].title = "Нова назва"

        self.assertEqual(
            self.playlist.songs()[0].title,
            "Нова назва"
        )

    def test_deep_copy(self):
        copied = self.playlist.deep_copy()

        copied.songs()[0].title = "Нова назва"

        self.assertEqual(
            self.playlist.songs()[0].title,
            "Перша пісня"
        )

    def test_copies_have_separate_lists(self):
        shallow = self.playlist.shallow_copy()
        deep = self.playlist.deep_copy()

        self.assertIsNot(shallow.songs(), self.playlist.songs())
        self.assertIsNot(deep.songs(), self.playlist.songs())

    def test_invalid_song(self):
        with self.assertRaises(TypeError):
            self.playlist.add("Не пісня")


if __name__ == "__main__":
    unittest.main()
