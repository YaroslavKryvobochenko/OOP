import importlib.util
from pathlib import Path

path = Path(__file__).parent / "12.2 Course.py"
spec = importlib.util.spec_from_file_location("course_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

Course = module.Course

course = Course("Python", 2)
course.enroll("Іван")
assert course.students() == ("Іван",)

course.enroll("Олена")
assert len(course.students()) == 2

try:
    course.enroll("Петро")
    assert False
except ValueError:
    assert True

try:
    course.enroll("Іван")
    assert False
except ValueError:
    assert True

print("12.2: усі перевірки пройдено")
