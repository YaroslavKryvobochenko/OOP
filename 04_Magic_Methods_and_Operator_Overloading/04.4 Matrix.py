class Matrix:
    """Матриця з числовими елементами."""

    def __init__(self, data):
        if not isinstance(data, (list, tuple)) or len(data) == 0:
            raise ValueError("Матриця не може бути порожньою")

        if not all(isinstance(row, (list, tuple)) for row in data):
            raise ValueError("Рядки матриці мають бути списками")

        columns = len(data[0])

        if columns == 0:
            raise ValueError("Рядок матриці не може бути порожнім")

        for row in data:
            if len(row) != columns:
                raise ValueError("Усі рядки мають бути однакової довжини")

            for value in row:
                if not isinstance(value, (int, float)) or isinstance(value, bool):
                    raise ValueError("Елементи матриці мають бути числами")

        self.data = [list(row) for row in data]
        self.rows = len(data)
        self.columns = columns

    def __str__(self):
        return "\n".join(str(row) for row in self.data)

    def __repr__(self):
        return f"Matrix({self.data!r})"

    def __getitem__(self, index):
        if isinstance(index, tuple):
            if len(index) != 2:
                raise IndexError("Потрібно вказати два індекси")
            row, column = index
            return self.data[row][column]

        return self.data[index].copy()

    def __add__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented

        if self.rows != other.rows or self.columns != other.columns:
            raise ValueError("Розміри матриць мають збігатися")

        result = []

        for i in range(self.rows):
            row = []
            for j in range(self.columns):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)

        return Matrix(result)

    def __mul__(self, other):
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            result = []

            for row in self.data:
                result.append([value * other for value in row])

            return Matrix(result)

        if not isinstance(other, Matrix):
            return NotImplemented

        if self.columns != other.rows:
            raise ValueError("Несумісні розміри матриць")

        result = []

        for i in range(self.rows):
            row = []

            for j in range(other.columns):
                value = 0

                for k in range(self.columns):
                    value += self.data[i][k] * other.data[k][j]

                row.append(value)

            result.append(row)

        return Matrix(result)

    def __rmul__(self, number):
        return self * number

    def __eq__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        return self.data == other.data


if __name__ == "__main__":
    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[5, 6], [7, 8]])

    print("Матриця A:")
    print(a)

    print("A + B:")
    print(a + b)

    print("A * 2:")
    print(a * 2)

    print("A * B:")
    print(a * b)

    print("Елемент A[0, 1]:", a[0, 1])
    print("Елемент A[0][1]:", a[0][1])
