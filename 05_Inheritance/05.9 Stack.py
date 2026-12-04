class Stack:
    """Базовий клас стека."""

    def __init__(self):
        self.items = []

    def push(self, item):
        """Додає елемент у стек."""
        self.items.append(item)

    def pop(self):
        """Видаляє та повертає верхній елемент."""
        if not self.items:
            raise IndexError("Стек порожній")

        return self.items.pop()

    def __len__(self):
        return len(self.items)


class LimitedStack(Stack):
    """Стек з обмеженою кількістю елементів."""

    def __init__(self, max_size):
        super().__init__()

        if max_size < 0:
            raise ValueError("Розмір не може бути від'ємним")

        self.max_size = max_size

    def push(self, item):
        if len(self.items) >= self.max_size:
            raise OverflowError("Стек переповнений")

        super().push(item)


class CountingStack(LimitedStack):
    """Стек, який рахує успішні додавання елементів."""

    def __init__(self, max_size):
        super().__init__(max_size)
        self.push_count = 0

    def push(self, item):
        super().push(item)
        self.push_count += 1


if __name__ == "__main__":
    stack = Stack()
    stack.push(10)
    stack.push(20)

    limited = LimitedStack(2)
    limited.push("A")
    limited.push("B")

    counting = CountingStack(3)
    counting.push(1)
    counting.push(2)

    print("Звичайний стек:", stack.items)
    print("Обмежений стек:", limited.items)
    print("Кількість додавань:", counting.push_count)
