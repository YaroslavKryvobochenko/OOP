class Enrollment:
    """Creator: об'єкт створюється курсом для запису студента."""

    def __init__(self, student):
        """Створює запис студента на курс."""
        self.student = student


class Course:
    """Creator: створює Enrollment, бо керує списком записаних студентів."""

    def __init__(self, title, capacity):
        """Створює курс з обмеженою кількістю місць."""
        if capacity < 0:
            raise ValueError("Місткість не може бути від'ємною")

        self.title = title
        self.capacity = capacity
        self.__enrollments = []

    def enroll(self, student):
        """Записує студента на курс."""
        if student in self.students():
            raise ValueError("Студент уже записаний")

        if len(self.__enrollments) >= self.capacity:
            raise ValueError("На курсі немає вільних місць")

        enrollment = Enrollment(student)
        self.__enrollments.append(enrollment)

        return enrollment

    def students(self):
        """Повертає незмінний список студентів."""
        return tuple(item.student for item in self.__enrollments)


if __name__ == "__main__":
    course = Course("Python", 2)

    course.enroll("Іван")
    course.enroll("Олена")

    print(course.students())
