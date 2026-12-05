import unittest
import importlib.util
from pathlib import Path

path = Path(__file__).parent / "11.10 Registration.py"

spec = importlib.util.spec_from_file_location(
    "registration_module", path
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

User = module.User
NameValidator = module.NameValidator
EmailValidator = module.EmailValidator
EmailDomainValidator = module.EmailDomainValidator
InMemoryRepository = module.InMemoryRepository
FakeNotifier = module.FakeNotifier
RegistrationService = module.RegistrationService


class TestRegistration(unittest.TestCase):

    def setUp(self):
        self.repository = InMemoryRepository()
        self.notifier = FakeNotifier()

        self.service = RegistrationService(
            [
                NameValidator(),
                EmailValidator()
            ],
            self.repository,
            self.notifier
        )

        self.user = User("Іван", "ivan@example.com")

    def test_successful_registration(self):
        result = self.service.register(self.user)

        self.assertEqual(result, self.user)
        self.assertEqual(
            self.repository.users,
            [self.user]
        )

    def test_notification_is_sent(self):
        self.service.register(self.user)

        self.assertEqual(
            self.notifier.messages,
            ["Користувача Іван зареєстровано"]
        )

    def test_empty_name(self):
        user = User("", "ivan@example.com")

        with self.assertRaises(ValueError):
            self.service.register(user)

        self.assertEqual(self.repository.users, [])

    def test_invalid_email(self):
        user = User("Іван", "invalid-email")

        with self.assertRaises(ValueError):
            self.service.register(user)

        self.assertEqual(self.repository.users, [])

    def test_new_validator(self):
        service = RegistrationService(
            [
                NameValidator(),
                EmailValidator(),
                EmailDomainValidator()
            ],
            self.repository,
            self.notifier
        )

        user = User("Петро", "petro@example.com")

        result = service.register(user)

        self.assertEqual(result, user)

    def test_new_validator_rejects_email(self):
        service = RegistrationService(
            [
                NameValidator(),
                EmailValidator(),
                EmailDomainValidator()
            ],
            self.repository,
            self.notifier
        )

        user = User("Петро", "petro@example.ua")

        with self.assertRaises(ValueError):
            service.register(user)

        self.assertEqual(self.repository.users, [])
        self.assertEqual(self.notifier.messages, [])


if __name__ == "__main__":
    unittest.main()
