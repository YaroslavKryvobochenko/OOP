import copy


class Song:
    """Пісня. Частина композиції Playlist."""

    def __init__(self, title):
        self.title = title


class Playlist:
    """Плейлист. Композиція: містить об'єкти Song."""

    def __init__(self):
        self.__songs = []

    def add(self, song):
        if not isinstance(song, Song):
            raise TypeError("Можна додавати лише Song")

        self.__songs.append(song)

    def songs(self):
        """Повертає кортеж пісень."""
        return tuple(self.__songs)

    def shallow_copy(self):
        """Створює новий плейлист із тими самими об'єктами Song."""
        result = Playlist()
        result.__songs = self.__songs.copy()

        return result

    def deep_copy(self):
        """Створює плейлист з окремими копіями пісень."""
        result = Playlist()
        result.__songs = copy.deepcopy(self.__songs)

        return result


if __name__ == "__main__":
    original = Playlist()

    original.add(Song("Пісня 1"))
    original.add(Song("Пісня 2"))

    shallow = original.shallow_copy()
    deep = original.deep_copy()

    shallow.songs()[0].title = "Змінена пісня"

    print("Оригінал:", [song.title for song in original.songs()])
    print("Поверхнева копія:", [song.title for song in shallow.songs()])
    print("Глибока копія:", [song.title for song in deep.songs()])
