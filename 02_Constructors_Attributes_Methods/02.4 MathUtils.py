class MathUtils:
    """Клас із математичними методами."""

    @staticmethod
    def gcd(a, b):
        """Знаходить найбільший спільний дільник."""
        a = abs(a)
        b = abs(b)

        while b != 0:
            a, b = b, a % b

        return a

    @staticmethod
    def is_prime(n):
        """Перевіряє, чи є число простим."""
        if n < 2:
            return False

        for i in range(2, n):
            if n % i == 0:
                return False

        return True

    @staticmethod
    def factorial(n):
        """Обчислює факторіал числа."""
        if n < 0:
            raise ValueError("Число не може бути від'ємним")

        result = 1

        for i in range(1, n + 1):
            result *= i

        return result

    @staticmethod
    def fibonacci(n):
        """Повертає число Фібоначчі за номером."""
        if n < 0:
            raise ValueError("Номер не може бути від'ємним")

        a = 0
        b = 1

        for i in range(n):
            a, b = b, a + b

        return a


if __name__ == "__main__":
    print("НСД:", MathUtils.gcd(12, 8))
    print("Просте число:", MathUtils.is_prime(7))
    print("Факторіал:", MathUtils.factorial(5))
    print("Число Фібоначчі:", MathUtils.fibonacci(7))
