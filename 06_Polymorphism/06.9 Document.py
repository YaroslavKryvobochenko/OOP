class PlainText:
    """Форматує документ як звичайний текст."""

    def render(self, elements):
        """Перетворює елементи на звичайний текст."""
        result = []

        for element in elements:
            kind = element["type"]
            text = element["text"]

            if kind == "list":
                for item in text:
                    result.append(f"- {item}")
            else:
                result.append(text)

        return "\n".join(result)


class Markdown:
    """Форматує документ у Markdown."""

    def render(self, elements):
        """Перетворює елементи на Markdown."""
        result = []

        for element in elements:
            kind = element["type"]
            text = element["text"]

            if kind == "heading":
                result.append(f"# {text}")
            elif kind == "paragraph":
                result.append(text)
            elif kind == "list":
                for item in text:
                    result.append(f"- {item}")

        return "\n\n".join(result)


class Html:
    """Форматує документ у HTML."""

    def render(self, elements):
        """Перетворює елементи на HTML."""
        result = []

        for element in elements:
            kind = element["type"]
            text = element["text"]

            if kind == "heading":
                result.append(f"<h1>{text}</h1>")
            elif kind == "paragraph":
                result.append(f"<p>{text}</p>")
            elif kind == "list":
                items = ""

                for item in text:
                    items += f"<li>{item}</li>"

                result.append(f"<ul>{items}</ul>")

        return "\n".join(result)


class Document:
    """Документ, який використовує різні формати."""

    def render(self, elements):
        """Повертає документ у вибраному форматі."""
        raise NotImplementedError


if __name__ == "__main__":
    elements = [
        {"type": "heading", "text": "Мій документ"},
        {"type": "paragraph", "text": "Це приклад документа."},
        {"type": "list", "text": ["Перший пункт", "Другий пункт"]}
    ]

    formatters = [PlainText(), Markdown(), Html()]

    for formatter in formatters:
        print(formatter.render(elements))
        print()
