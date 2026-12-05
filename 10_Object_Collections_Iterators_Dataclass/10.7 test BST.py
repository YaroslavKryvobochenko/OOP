import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "10.7 BST.py"

специфікація = importlib.util.spec_from_file_location(
    "bst_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

BST = модуль.BST


class TestBST(unittest.TestCase):

    def setUp(self):
        self.tree = BST()

        for number in [5, 3, 7, 1, 4, 6, 8]:
            self.tree.insert(number)

    def test_insert_and_search(self):
        self.assertIn(5, self.tree)
        self.assertIn(4, self.tree)
        self.assertNotIn(10, self.tree)

    def test_length(self):
        self.assertEqual(len(self.tree), 7)

    def test_duplicate(self):
        self.tree.insert(5)

        self.assertEqual(len(self.tree), 7)

    def test_inorder(self):
        self.assertEqual(
            list(self.tree),
            [1, 3, 4, 5, 6, 7, 8]
        )

    def test_height(self):
        self.assertEqual(self.tree.height(), 3)

    def test_min_and_max(self):
        self.assertEqual(self.tree.min(), 1)
        self.assertEqual(self.tree.max(), 8)

    def test_empty_tree(self):
        tree = BST()

        self.assertEqual(len(tree), 0)
        self.assertEqual(tree.height(), 0)

        with self.assertRaises(ValueError):
            tree.min()


if __name__ == "__main__":
    unittest.main()
