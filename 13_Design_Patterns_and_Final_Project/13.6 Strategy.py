
class BubbleSort:
    """Сортування методом бульбашки."""

    def sort(self, data):
        result = data.copy()

        for i in range(len(result)):
            for j in range(len(result) - i - 1):
                if result[j] > result[j + 1]:
                    result[j], result[j + 1] = result[j + 1], result[j]

        return result


class InsertionSort:
    """Сортування методом вставок."""

    def sort(self, data):
        result = data.copy()

        for i in range(1, len(result)):
            value = result[i]
            j = i - 1

            while j >= 0 and result[j] > value:
                result[j + 1] = result[j]
                j -= 1

            result[j + 1] = value

        return result


class MergeSort:
    """Сортування злиттям."""

    def sort(self, data):
        if len(data) <= 1:
            return data.copy()

        middle = len(data) // 2
        left = self.sort(data[:middle])
        right = self.sort(data[middle:])

        result = []
        i = 0
        j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])

        return result


class Sorter:
    """Використовує вибрану стратегію сортування."""

    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        """Змінює алгоритм сортування."""
        self.strategy = strategy

    def sort(self, data):
        """Сортує дані вибраним алгоритмом."""
        return self.strategy.sort(data)


class CountingSort:
    """Сортування бульбашкою з підрахунком порівнянь."""

    def __init__(self):
        self.comparisons = 0

    def sort(self, data):
        self.comparisons = 0
        result = data.copy()

        for i in range(len(result)):
            for j in range(len(result) - i - 1):
                self.comparisons += 1

                if result[j] > result[j + 1]:
                    result[j], result[j + 1] = result[j + 1], result[j]

        return result


# Приклад роботи
numbers = [5, 2, 8, 1, 3]

sorter = Sorter(BubbleSort())
print("Бульбашка:", sorter.sort(numbers))

sorter.set_strategy(MergeSort())
print("Злиття:", sorter.sort(numbers))

counter = CountingSort()
print("Результат:", counter.sort(numbers))
print("Кількість порівнянь:", counter.comparisons)
