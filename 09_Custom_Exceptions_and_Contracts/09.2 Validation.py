class ValidationError(Exception):
    """Помилка перевірки поля користувача."""

    def __init__(self, field, message):
        self.field = field
        self.message = message

        super().__init__(f"{field}: {message}")


def validate_user(data):
    """Перевіряє користувача та зупиняється на першій помилці."""
    name = data.get("name")

    if not isinstance(name, str) or not name.strip():
        raise ValidationError("name", "Ім'я не може бути порожнім")

    age = data.get("age")

    if not isinstance(age, int) or isinstance(age, bool):
        raise ValidationError("age", "Вік має бути цілим числом")

    if age < 0 or age > 150:
        raise ValidationError("age", "Вік має бути від 0 до 150")

    email = data.get("email")

    if not isinstance(email, str) or "@" not in email:
        raise ValidationError("email", "Email повинен містити @")

    return True


def collect_errors(data):
    """Повертає список усіх помилок користувача."""
    errors = []

    try:
        validate_user({"name": data.get("name")})
    except ValidationError as error:
        errors.append(error)

    try:
        validate_user({
            "name": "Тест",
            "age": data.get("age")
        })
    except ValidationError as error:
        errors.append(error)

    try:
        validate_user({
            "name": "Тест",
            "age": 20,
            "email": data.get("email")
        })
    except ValidationError as error:
        errors.append(error)

    return errors


if __name__ == "__main__":
    user = {
        "name": "",
        "age": 200,
        "email": "wrong-email"
    }

    try:
        validate_user(user)
    except ValidationError as error:
        print("Перша помилка:", error)

    for error in collect_errors(user):
        print(error)
