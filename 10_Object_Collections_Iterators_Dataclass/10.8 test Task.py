import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "10.8 Task.py"

специфікація = importlib.util.spec_from_file_location(
    "task_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Task = модуль.Task
Status = модуль.Status
Priority = модуль.Priority
by_status = модуль.by_status
next_task = модуль.next_task


class TestTask(unittest.TestCase):

    def test_default_values(self):
        task = Task("Python")

        self.assertEqual(task.status, Status.TODO)
        self.assertEqual(task.priority, Priority.MEDIUM)

    def test_advance(self):
        task = Task("Python")

        task.advance()
        self.assertEqual(task.status, Status.DOING)

        task.advance()
        self.assertEqual(task.status, Status.DONE)

    def test_done_does_not_change(self):
        task = Task("Python", status=Status.DONE)

        task.advance()

        self.assertEqual(task.status, Status.DONE)

    def test_by_status(self):
        tasks = [
            Task("A"),
            Task("B", status=Status.DOING),
            Task("C", status=Status.DONE)
        ]

        result = by_status(tasks, Status.DOING)

        self.assertEqual([task.title for task in result], ["B"])

    def test_next_task(self):
        tasks = [
            Task("A", Priority.LOW),
            Task("B", Priority.HIGH),
            Task("C", Priority.MEDIUM, Status.DONE)
        ]

        self.assertEqual(next_task(tasks).title, "B")

    def test_no_active_tasks(self):
        tasks = [
            Task("A", status=Status.DONE)
        ]

        self.assertIsNone(next_task(tasks))


if __name__ == "__main__":
    unittest.main()
