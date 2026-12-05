import importlib.util
from pathlib import Path

path = Path(__file__).parent / "12.8 ChatRoom.py"
spec = importlib.util.spec_from_file_location("chat_module", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

ChatUser = module.ChatUser
ChatRoom = module.ChatRoom

room = ChatRoom()
ivan = ChatUser("Іван")
olena = ChatUser("Олена")

ivan.join(room)
olena.join(room)

ivan.say("Привіт!")
assert olena.messages() == ("Іван: Привіт!",)
assert ivan.messages() == ()

olena.leave()
ivan.say("Ще одне повідомлення")
assert olena.messages() == ("Іван: Привіт!",)

try:
    olena.say("Привіт")
    assert False
except RuntimeError:
    assert True

print("12.8: усі перевірки пройдено")
