import importlib.util
from pathlib import Path

path = Path(__file__).parent / "12.3 Todo.py"
spec = importlib.util.spec_from_file_location("todo_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

TodoList = module.TodoList
TodoController = module.TodoController
run_ui = module.run_ui

controller = TodoController(TodoList())

assert controller.handle("add Вивчити Python") == "Задачу додано"
assert controller.handle("done 1") == "Задачу виконано"
assert "✓" in controller.handle("list")

assert controller.handle("unknown") == "Невідома команда"
assert controller.handle("done 5") == "Такої задачі немає"

answers = run_ui(controller, ["add Тест", "list"])
assert answers[0] == "Задачу додано"
assert "Тест" in answers[1]

print("12.3: усі перевірки пройдено")
