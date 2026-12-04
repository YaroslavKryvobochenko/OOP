class Playlist:
    """Список музичних композицій."""

    def __init__(self, songs=None):
        if songs is None:
            songs = []

        if not isinstance(songs, (list, tuple)):
            raise ValueError("Пісні потрібно передати списком")

        for song in songs:
            if not isinstance(song, str) or not song.strip():
                raise ValueError("Назва пісні не може бути порожньою")

        self.songs = list(songs)

    def __str__(self):
        return ", ".join(self.songs)

    def __repr__(self):
        return f"Playlist({self.songs!r})"

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return Playlist(self.songs[index])

        return self.songs[index]

    def __contains__(self, song):
        return song in self.songs

    def __iter__(self):
        return iter(self.songs)

    def __bool__(self):
        return len(self.songs) > 0

    def __add__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented

        return Playlist(self.songs + other.songs)

    def __iadd__(self, song):
        if not isinstance(song, str) or not song.strip():
            raise ValueError("Назва пісні не може бути порожньою")

        self.songs.append(song)
        return self


if __name__ == "__main__":
    a = Playlist(["Song 1", "Song 2"])
    b = Playlist(["Song 3"])

    print("Плейлист A:", a)
    print("Плейлист B:", b)
    print("Об'єднання:", a + b)

    a += "Song 4"

    print("Після додавання:", a)
    print("Кількість пісень:", len(a))

    for song in a:
        print(song)
