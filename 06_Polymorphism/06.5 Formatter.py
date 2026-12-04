class TextFormatter:
    """Базовий клас форматувальника."""

    def format(self, s):
        """Повертає текст без змін."""
        return s


class UpperFormatter(TextFormatter):
    """Перетворює текст на великі літери."""

    def format(self, s):
        return s.upper()


class ReverseFormatter(TextFormatter):
    """Перевертає текст."""

    def format(self, s):
        return s[::-1]


class TrimFormatter(TextFormatter):
    """Видаляє пробіли на початку та в кінці."""

    def format(self, s):
        return s.strip()


class CensorFormatter(TextFormatter):
    """Замінює заборонені слова зірочками."""

    def __init__(self, words):
        self.words = words

    def format(self, s):
        for word in self.words:
            s = s.replace(word, "*" * len(word))

        return s


class Pipeline:
    """Послідовно застосовує форматувальники."""

    def __init__(self, formatters):
        self.formatters = formatters

    def format(self, s):
        """Передає текст усім форматувальникам по черзі."""
        for formatter in self.formatters:
            s = formatter.format(s)

        return s


if __name__ == "__main__":
    formatters = [
        TrimFormatter(),
        CensorFormatter(["погано"]),
        UpperFormatter()
    ]

    pipeline = Pipeline(formatters)

    texts = ["  це погано  ", "привіт", "гарний день"]

    for text in texts:
        print(pipeline.format(text))
