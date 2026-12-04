class Notifier:
    """Базовий клас сповіщень."""

    def send(self, to, text):
        """Формує повідомлення для отримувача."""
        return f"Повідомлення для {to}: {text}"


class EmailNotifier(Notifier):
    """Надсилання повідомлень електронною поштою."""

    def send(self, to, text):
        return f"Email для {to}: {text}"


class SmsNotifier(Notifier):
    """Надсилання SMS з обмеженням довжини тексту."""

    def send(self, to, text):
        short_text = text[:20]
        return f"SMS для {to}: {short_text}"


class PushNotifier(Notifier):
    """Надсилання push-повідомлень."""

    def send(self, to, text):
        return f"Push для {to}: {text}"


def broadcast(notifiers, to, text):
    """Надсилає повідомлення через усі способи сповіщення."""
    messages = []

    for notifier in notifiers:
        messages.append(notifier.send(to, text))

    return messages


if __name__ == "__main__":
    notifiers = [
        EmailNotifier(),
        SmsNotifier(),
        PushNotifier()
    ]

    messages = broadcast(
        notifiers,
        "user@example.com",
        "Ваше замовлення готове до отримання!"
    )

    for message in messages:
        print(message)
