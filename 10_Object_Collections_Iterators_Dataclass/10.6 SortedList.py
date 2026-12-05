from bisect import bisect_left


class SortedList:
    """Список, який завжди зберігає елементи відсортованими."""

    def __init__(self, items=None):
        """Створює відсортований список."""
        self.__items = sorted(items) if items is not None else []

    def add(self, value):
        """Додає елемент у правильне місце."""
        position = bisect_left(self.__items, value)
        self.__items.insert(position, value)

    def remove(self, value):
        """Видаляє елемент або кидає ValueError."""
        position = bisect_left(self.__items, value)

        if position == len(self.__items):
            raise ValueError("Елемент не знайдено")

        if self.__items[position] != value:
            raise ValueError("Елемент не знайдено")

        self.__items.pop(position)

    def __contains__(self, value):
        """Перевіряє наявність елемента двійковим пошуком."""
        position = bisect_left(self.__items, value)

        return (
            position < len(self.__items)
            and self.__items[position] == value
        )

    def __len__(self):
        """Повертає кількість елементів."""
        return len(self.__items)

    def __getitem__(self, index):
        """Повертає елемент або зріз."""
        return self.__items[index]

    def __iter__(self):
        """Повертає ітератор елементів."""
        return iter(self.__items)

    def __repr__(self):
        """Повертає текстове представлення колекції."""
        return f"SortedList({self.__items!r})"


if __name__ == "__main__":
    numbers = SortedList([5, 1, 3])

    numbers.add(2)
    numbers.remove(3)

    print(numbers)
    print("Є число 5:", 5 in numbers)
    print("Кількість:", len(numbers))
