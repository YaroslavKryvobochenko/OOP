class Book:
    """Клас для роботи з книгою."""

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 0

    def read(self, n):
        """Читає задану кількість сторінок."""
        if n > 0:
            self.current_page = min(
                self.current_page + n,
                self.pages
            )

    def progress(self):
        """Обчислює відсоток прочитаного."""
        return self.current_page / self.pages * 100

    def is_finished(self):
        """Перевіряє завершення читання."""
        return self.current_page == self.pages


if __name__ == "__main__":
    книга = Book("Кобзар", "Тарас Шевченко", 200)

    книга.read(50)

    print("Прочитано сторінок:", книга.current_page)
    print("Прогрес:", книга.progress(), "%")
    print("Книга завершена:", книга.is_finished())
