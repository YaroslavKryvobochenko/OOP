
from abc import ABC, abstractmethod


class TextEditor:
    """Простий текстовий редактор."""

    def __init__(self):
        self.text = ""

    def insert(self, position, value):
        """Вставляє текст."""
        if not 0 <= position <= len(self.text):
            raise ValueError("Некоректна позиція")

        self.text = (
            self.text[:position] + value + self.text[position:]
        )

    def delete(self, position, length):
        """Видаляє текст та повертає його."""
        if position < 0 or length < 0:
            raise ValueError("Некоректні параметри")

        if position + length > len(self.text):
            raise ValueError("Вихід за межі тексту")

        deleted = self.text[position:position + length]
        self.text = (
            self.text[:position] + self.text[position + length:]
        )

        return deleted


class Command(ABC):
    """Інтерфейс команди."""

    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass


class InsertCommand(Command):
    """Команда вставлення тексту."""

    def __init__(self, editor, position, value):
        self.editor = editor
        self.position = position
        self.value = value

    def execute(self):
        self.editor.insert(self.position, self.value)

    def undo(self):
        self.editor.delete(self.position, len(self.value))


class DeleteCommand(Command):
    """Команда видалення тексту."""

    def __init__(self, editor, position, length):
        self.editor = editor
        self.position = position
        self.length = length
        self.deleted = ""

    def execute(self):
        self.deleted = self.editor.delete(
            self.position,
            self.length
        )

    def undo(self):
        self.editor.insert(self.position, self.deleted)


class History:
    """Зберігає історію команд."""

    def __init__(self):
        self.done = []
        self.undone = []

    def execute(self, command):
        """Виконує команду."""
        command.execute()
        self.done.append(command)
        self.undone.clear()

    def undo(self):
        """Скасовує останню команду."""
        if not self.done:
            return

        command = self.done.pop()
        command.undo()
        self.undone.append(command)

    def redo(self):
        """Повторює скасовану команду."""
        if not self.undone:
            return

        command = self.undone.pop()
        command.execute()
        self.done.append(command)


# Приклад роботи
editor = TextEditor()
history = History()

history.execute(InsertCommand(editor, 0, "Привіт"))
print("Після вставлення:", editor.text)

history.undo()
print("Після скасування:", editor.text)

history.redo()
print("Після повторення:", editor.text)

history.execute(DeleteCommand(editor, 0, 2))
print("Після видалення:", editor.text)
