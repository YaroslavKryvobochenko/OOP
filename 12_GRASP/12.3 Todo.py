class TodoList:
    """Information Expert: керує власними задачами та їхнім станом."""

    def __init__(self):
        """Створює порожній список задач."""
        self.__tasks = []

    def add(self, text):
        """Додає нову задачу."""
        if not text.strip():
            raise ValueError("Текст задачі порожній")

        self.__tasks.append({
            "text": text,
            "done": False
        })

    def complete(self, number):
        """Позначає задачу виконаною."""
        if not 1 <= number <= len(self.__tasks):
            raise ValueError("Такої задачі немає")

        self.__tasks[number - 1]["done"] = True

    def show(self):
        """Повертає текстове представлення задач."""
        result = []

        for number, task in enumerate(self.__tasks, 1):
            status = "✓" if task["done"] else " "
            result.append(f"{number}. [{status}] {task['text']}")

        return "\n".join(result)


class TodoController:
    """Controller: обробляє команди та викликає методи моделі."""

    def __init__(self, todo_list):
        """Отримує модель списку задач."""
        self.todo_list = todo_list

    def handle(self, command):
        """Обробляє одну команду користувача."""
        parts = command.split(" ", 1)
        action = parts[0]

        if action == "add":
            if len(parts) < 2:
                return "Вкажіть текст задачі"

            self.todo_list.add(parts[1])
            return "Задачу додано"

        if action == "done":
            if len(parts) < 2:
                return "Вкажіть номер задачі"

            try:
                number = int(parts[1])
                self.todo_list.complete(number)
                return "Задачу виконано"
            except ValueError as error:
                return str(error)

        if action == "list":
            return self.todo_list.show()

        return "Невідома команда"


def run_ui(controller, lines):
    """Передає команди контролеру та збирає відповіді."""
    return [controller.handle(line) for line in lines]


if __name__ == "__main__":
    controller = TodoController(TodoList())

    commands = [
        "add Вивчити Python",
        "done 1",
        "list"
    ]

    for answer in run_ui(controller, commands):
        print(answer)
