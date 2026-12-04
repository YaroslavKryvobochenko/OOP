class Media:
    """Базовий клас медіафайлу."""

    def play(self):
        """Повертає повідомлення про відтворення."""
        raise NotImplementedError

    def duration(self):
        """Повертає тривалість у хвилинах."""
        raise NotImplementedError


class Song(Media):
    """Клас музичної композиції."""

    def __init__(self, title, minutes):
        self.title = title
        self.minutes = minutes

    def play(self):
        return f"Грає пісня: {self.title}"

    def duration(self):
        return self.minutes


class Podcast(Media):
    """Клас подкасту."""

    def __init__(self, title, minutes):
        self.title = title
        self.minutes = minutes

    def play(self):
        return f"Грає подкаст: {self.title}"

    def duration(self):
        return self.minutes


class Video(Media):
    """Клас відео."""

    def __init__(self, title, minutes):
        self.title = title
        self.minutes = minutes

    def play(self):
        return f"Відтворюється відео: {self.title}"

    def duration(self):
        return self.minutes


class MediaQueue:
    """Черга для відтворення різних медіафайлів."""

    def __init__(self):
        self.items = []

    def add(self, media):
        """Додає медіафайл до черги."""
        if not isinstance(media, Media):
            raise TypeError("Потрібно додати об'єкт Media")

        self.items.append(media)

    def total_duration(self):
        """Повертає загальну тривалість черги."""
        total = 0

        for media in self.items:
            total += media.duration()

        return total

    def play_all(self):
        """Відтворює всі медіафайли по черзі."""
        result = []

        for media in self.items:
            result.append(media.play())

        return result


if __name__ == "__main__":
    queue = MediaQueue()

    media_list = [
        Song("Моя пісня", 4),
        Podcast("Про Python", 30),
        Video("Урок програмування", 20)
    ]

    for media in media_list:
        queue.add(media)

    for message in queue.play_all():
        print(message)

    print("Загальна тривалість:", queue.total_duration(), "хв.")
