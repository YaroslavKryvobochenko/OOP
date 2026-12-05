from enum import Enum, IntEnum
from dataclasses import dataclass


class Status(Enum):
    """Можливі статуси завдання."""
    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class Priority(IntEnum):
    """Рівні пріоритету завдання."""
    LOW = 1
    MEDIUM = 2
    HIGH = 3


@dataclass
class Task:
    """Завдання з назвою, пріоритетом і статусом."""
    title: str
    priority: Priority = Priority.MEDIUM
    status: Status = Status.TODO

    def advance(self):
        """Переводить завдання до наступного статусу."""
        if self.status == Status.TODO:
            self.status = Status.DOING
        elif self.status == Status.DOING:
            self.status = Status.DONE


def by_status(tasks, status):
    """Повертає завдання з указаним статусом."""
    return [task for task in tasks if task.status == status]


def next_task(tasks):
    """Повертає незавершене завдання з найвищим пріоритетом."""
    active = [
        task for task in tasks
        if task.status != Status.DONE
    ]

    if not active:
        return None

    return max(active, key=lambda task: task.priority)


if __name__ == "__main__":
    tasks = [
        Task("Вивчити Python", Priority.HIGH),
        Task("Написати тести", Priority.MEDIUM),
        Task("Прочитати документацію", Priority.LOW)
    ]

    tasks[0].advance()

    print("У роботі:", by_status(tasks, Status.DOING))
    print("Наступне завдання:", next_task(tasks))
