import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "10.5 Generators.py"

специфікація = importlib.util.spec_from_file_location(
    "generators_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

chunks = модуль.chunks
windows = модуль.windows
take = модуль.take
primes = модуль.primes


class TestGenerators(unittest.TestCase):

    def test_chunks(self):
        self.assertEqual(
            list(chunks([1, 2, 3, 4, 5], 2)),
            [[1, 2], [3, 4], [5]]
        )

    def test_empty_chunks(self):
        self.assertEqual(list(chunks([], 2)), [])

    def test_windows(self):
        self.assertEqual(
            list(windows([1, 2, 3, 4], 3)),
            [(1, 2, 3), (2, 3, 4)]
        )

    def test_take(self):
        self.assertEqual(list(take(range(10), 3)), [0, 1, 2])

    def test_primes(self):
        self.assertEqual(
            list(take(primes(), 7)),
            [2, 3, 5, 7, 11, 13, 17]
        )

    def test_generator_is_lazy(self):
        calls = []

        def source():
            for number in range(3):
                calls.append(number)
                yield number

        result = take(source(), 2)

        self.assertEqual(calls, [])
        self.assertEqual(list(result), [0, 1])
        self.assertEqual(calls, [0, 1])

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            list(chunks([1, 2], 0))


if __name__ == "__main__":
    unittest.main()
