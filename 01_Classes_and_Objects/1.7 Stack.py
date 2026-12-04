class Stack:
    """Клас для роботи зі стеком."""

    def __init__(self):
        self.items = []

    def push(self, x):
        """Додає елемент у стек."""
        self.items.append(x)

    def pop(self):
        """Видаляє та повертає останній елемент."""
        if self.is_empty():
            return None

        return self.items.pop()

    def peek(self):
        """Повертає останній елемент без видалення."""
        if self.is_empty():
            return None

        return self.items[-1]

    def size(self):
        """Повертає кількість елементів."""
        return len(self.items)

    def is_empty(self):
        """Перевіряє, чи порожній стек."""
        return len(self.items) == 0


if __name__ == "__main__":
    стек = Stack()

    стек.push(10)
    стек.push(20)

    print("Останній елемент:", стек.peek())
    print("Видалений елемент:", стек.pop())
    print("Розмір:", стек.size())
