class Node:
    """Вузол бінарного дерева пошуку."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    """Бінарне дерево пошуку."""

    def __init__(self):
        self.root = None
        self._size = 0

    def insert(self, value):
        """Додає значення до дерева."""
        if self.root is None:
            self.root = Node(value)
            self._size += 1
            return

        current = self.root

        while True:
            if value == current.value:
                return

            if value < current.value:
                if current.left is None:
                    current.left = Node(value)
                    self._size += 1
                    return

                current = current.left

            else:
                if current.right is None:
                    current.right = Node(value)
                    self._size += 1
                    return

                current = current.right

    def __contains__(self, value):
        """Перевіряє наявність значення."""
        current = self.root

        while current is not None:
            if value == current.value:
                return True

            if value < current.value:
                current = current.left
            else:
                current = current.right

        return False

    def __len__(self):
        """Повертає кількість унікальних значень."""
        return self._size

    def _inorder(self, node):
        """Генерує значення у порядку зліва-направо."""
        if node is not None:
            yield from self._inorder(node.left)
            yield node.value
            yield from self._inorder(node.right)

    def __iter__(self):
        """Повертає генератор обходу дерева."""
        yield from self._inorder(self.root)

    def height(self):
        """Повертає висоту дерева в рівнях."""
        def get_height(node):
            if node is None:
                return 0

            return 1 + max(
                get_height(node.left),
                get_height(node.right)
            )

        return get_height(self.root)

    def min(self):
        """Повертає найменше значення."""
        if self.root is None:
            raise ValueError("Дерево порожнє")

        current = self.root

        while current.left is not None:
            current = current.left

        return current.value

    def max(self):
        """Повертає найбільше значення."""
        if self.root is None:
            raise ValueError("Дерево порожнє")

        current = self.root

        while current.right is not None:
            current = current.right

        return current.value


if __name__ == "__main__":
    tree = BST()

    for number in [5, 3, 7, 1, 4, 6, 8]:
        tree.insert(number)

    print("Обхід:", list(tree))
    print("Кількість:", len(tree))
    print("Висота:", tree.height())
    print("Мінімум:", tree.min())
    print("Максимум:", tree.max())
