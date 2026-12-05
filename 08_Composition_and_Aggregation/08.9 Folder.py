class File:
    """Файл. Частина композиції Folder."""

    def __init__(self, name, size):
        if not name:
            raise ValueError("Назва файлу не може бути порожньою")

        if size < 0:
            raise ValueError("Розмір не може бути від'ємним")

        self.name = name
        self.size = size


class Folder:
    """Папка. Композиція: може містити власні File та Folder."""

    def __init__(self, name):
        if not name:
            raise ValueError("Назва папки не може бути порожньою")

        self.name = name
        self.__items = []

    def add(self, item):
        if not isinstance(item, (File, Folder)):
            raise TypeError("Можна додавати лише File або Folder")

        if item is self:
            raise ValueError("Папка не може містити саму себе")

        if isinstance(item, Folder) and item._contains(self):
            raise ValueError("Не можна створювати циклічну структуру")

        self.__items.append(item)

    def _contains(self, folder):
        """Перевіряє, чи є папка всередині поточної папки."""
        for item in self.__items:
            if item is folder:
                return True

            if isinstance(item, Folder) and item._contains(folder):
                return True

        return False

    def total_size(self):
        total = 0

        for item in self.__items:
            if isinstance(item, File):
                total += item.size
            else:
                total += item.total_size()

        return total

    def count_files(self):
        total = 0

        for item in self.__items:
            if isinstance(item, File):
                total += 1
            else:
                total += item.count_files()

        return total

    def find(self, name, path=None):
        """Повертає шлях до першого знайденого файлу або папки."""
        if path is None:
            path = self.name

        if self.name == name:
            return path

        for item in self.__items:
            item_path = f"{path}/{item.name}"

            if item.name == name:
                return item_path

            if isinstance(item, Folder):
                result = item.find(name, item_path)

                if result is not None:
                    return result

        return None

    def items(self):
        """Повертає кортеж елементів папки."""
        return tuple(self.__items)


if __name__ == "__main__":
    root = Folder("root")
    documents = Folder("documents")
    images = Folder("images")

    root.add(documents)
    root.add(images)

    documents.add(File("notes.txt", 10))
    documents.add(File("report.pdf", 50))
    images.add(File("photo.png", 100))

    print("Загальний розмір:", root.total_size())
    print("Кількість файлів:", root.count_files())
    print("Шлях:", root.find("photo.png"))
