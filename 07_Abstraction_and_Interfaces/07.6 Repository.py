from abc import ABC, abstractmethod


class Repository(ABC):
    """Абстрактний інтерфейс сховища сутностей."""

    @abstractmethod
    def add(self, entity):
        """Додає сутність."""
        pass

    @abstractmethod
    def get(self, id):
        """Повертає сутність за ідентифікатором."""
        pass

    @abstractmethod
    def all(self):
        """Повертає всі сутності."""
        pass

    @abstractmethod
    def remove(self, id):
        """Видаляє сутність за ідентифікатором."""
        pass


class Student:
    """Студент з ідентифікатором та ім'ям."""

    def __init__(self, id, name):
        if not name.strip():
            raise ValueError("Ім'я не може бути порожнім")

        self.id = id
        self.name = name

    def __repr__(self):
        return f"Student({self.id}, {self.name!r})"


class InMemoryRepository(Repository):
    """Сховище студентів у пам'яті."""

    def __init__(self):
        self.students = {}

    def add(self, entity):
        if entity.id in self.students:
            raise ValueError("Такий id вже існує")

        self.students[entity.id] = entity

    def get(self, id):
        if id not in self.students:
            raise KeyError(id)

        return self.students[id]

    def all(self):
        return list(self.students.values())

    def remove(self, id):
        if id not in self.students:
            raise KeyError(id)

        del self.students[id]


if __name__ == "__main__":
    repository = InMemoryRepository()

    repository.add(Student(1, "Олена"))
    repository.add(Student(2, "Іван"))

    print(repository.get(1))
    print(repository.all())

    repository.remove(2)

    print(repository.all())
