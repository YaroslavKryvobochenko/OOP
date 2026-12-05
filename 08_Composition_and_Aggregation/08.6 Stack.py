class Stack:
    """Стек. Композиція: містить власний список для зберігання даних."""

    def __init__(self):
        self.__items = []

    def push(self, item):
        """Додає елемент на вершину стека."""
        self.__items.append(item)

    def pop(self):
        """Видаляє та повертає верхній елемент."""
        if not self.__items:
            raise IndexError("Стек порожній")

        return self.__items.pop()

    def peek(self):
        """Повертає верхній елемент без видалення."""
        if not self.__items:
            raise IndexError("Стек порожній")

        return self.__items[-1]

    def size(self):
        """Повертає кількість елементів."""
        return len(self.__items)


if __name__ == "__main__":
    stack = Stack()

    stack.push("Перший")
    stack.push("Другий")
    stack.push("Третій")

    print("Верхній елемент:", stack.peek())
    print("Кількість:", stack.size())
    print("Видалено:", stack.pop())
    print("Кількість:", stack.size())
