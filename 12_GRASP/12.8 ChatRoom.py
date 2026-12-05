class ChatUser:
    """Indirection: користувач спілкується через кімнату."""

    def __init__(self, name):
        """Створює користувача."""
        self.name = name
        self.__room = None
        self.__messages = []

    def join(self, room):
        """Приєднує користувача до кімнати."""
        if self.__room is not None:
            self.__room.leave(self)

        room.join(self)

    def leave(self):
        """Виходить із кімнати."""
        if self.__room is not None:
            self.__room.leave(self)

    def say(self, text):
        """Надсилає повідомлення через кімнату."""
        if self.__room is None:
            raise RuntimeError("Користувач не перебуває в кімнаті")

        self.__room.say(self, text)

    def _receive(self, sender, text):
        """Отримує повідомлення від кімнати."""
        self.__messages.append(f"{sender}: {text}")

    def messages(self):
        """Повертає копію отриманих повідомлень."""
        return tuple(self.__messages)

    def _set_room(self, room):
        """Встановлює поточну кімнату."""
        self.__room = room


class ChatRoom:
    """Indirection: посередник передає повідомлення між учасниками."""

    def __init__(self):
        """Створює порожню кімнату."""
        self.__users = []

    def join(self, user):
        """Додає користувача до кімнати."""
        if user not in self.__users:
            self.__users.append(user)
            user._set_room(self)

    def leave(self, user):
        """Видаляє користувача з кімнати."""
        if user in self.__users:
            self.__users.remove(user)
            user._set_room(None)

    def say(self, sender, text):
        """Надсилає повідомлення всім, крім відправника."""
        if sender not in self.__users:
            raise RuntimeError("Відправник не перебуває в кімнаті")

        for user in self.__users:
            if user is not sender:
                user._receive(sender.name, text)


if __name__ == "__main__":
    room = ChatRoom()

    ivan = ChatUser("Іван")
    olena = ChatUser("Олена")

    ivan.join(room)
    olena.join(room)

    ivan.say("Привіт!")

    print(olena.messages())
