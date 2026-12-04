import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "06.7 Media.py"

специфікація = importlib.util.spec_from_file_location(
    "media_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Media = модуль.Media
Song = модуль.Song
Podcast = модуль.Podcast
Video = модуль.Video
MediaQueue = модуль.MediaQueue


class TestMedia(unittest.TestCase):
    def test_song_play(self):
        song = Song("Пісня", 4)
        self.assertEqual(song.play(), "Грає пісня: Пісня")

    def test_total_duration(self):
        queue = MediaQueue()
        queue.add(Song("Пісня", 4))
        queue.add(Podcast("Подкаст", 30))
        queue.add(Video("Відео", 20))

        self.assertEqual(queue.total_duration(), 54)

    def test_play_all(self):
        queue = MediaQueue()
        queue.add(Song("Пісня", 4))
        queue.add(Video("Відео", 10))

        self.assertEqual(len(queue.play_all()), 2)

    def test_empty_queue(self):
        queue = MediaQueue()
        self.assertEqual(queue.total_duration(), 0)
        self.assertEqual(queue.play_all(), [])

    def test_inheritance(self):
        song = Song("Пісня", 4)
        self.assertIsInstance(song, Media)

    def test_invalid_media(self):
        queue = MediaQueue()

        with self.assertRaises(TypeError):
            queue.add("текст")


if __name__ == "__main__":
    unittest.main()
