import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "06.9 Document.py"

специфікація = importlib.util.spec_from_file_location(
    "document_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

PlainText = модуль.PlainText
Markdown = модуль.Markdown
Html = модуль.Html


class TestDocument(unittest.TestCase):
    def setUp(self):
        self.elements = [
            {"type": "heading", "text": "Заголовок"},
            {"type": "paragraph", "text": "Мій текст"},
            {"type": "list", "text": ["Пункт 1", "Пункт 2"]}
        ]

    def test_plain_text(self):
        result = PlainText().render(self.elements)

        self.assertIn("Заголовок", result)
        self.assertIn("Пункт 1", result)

    def test_markdown(self):
        result = Markdown().render(self.elements)

        self.assertIn("# Заголовок", result)
        self.assertIn("- Пункт 1", result)

    def test_html(self):
        result = Html().render(self.elements)

        self.assertIn("<h1>Заголовок</h1>", result)
        self.assertIn("<p>Мій текст</p>", result)

    def test_empty_document(self):
        self.assertEqual(PlainText().render([]), "")
        self.assertEqual(Markdown().render([]), "")
        self.assertEqual(Html().render([]), "")


if __name__ == "__main__":
    unittest.main()
