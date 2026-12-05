import importlib.util
from pathlib import Path
import unittest

шлях = Path(__file__).parent / "08.4 Team.py"

специфікація = importlib.util.spec_from_file_location(
    "team_module", шлях
)
модуль = importlib.util.module_from_spec(специфікація)
специфікація.loader.exec_module(модуль)

Employee = модуль.Employee
Team = модуль.Team


class TestTeam(unittest.TestCase):

    def setUp(self):
        self.anna = Employee("Анна", 30000)
        self.team = Team("Розробники")

    def test_add_member(self):
        self.team.add_member(self.anna)

        self.assertIn(self.anna, self.team.members())
        self.assertIn(self.team, self.anna.teams)

    def test_remove_member(self):
        self.team.add_member(self.anna)
        self.team.remove_member(self.anna)

        self.assertNotIn(self.anna, self.team.members())
        self.assertNotIn(self.team, self.anna.teams)

    def test_employee_in_two_teams(self):
        second_team = Team("Тестувальники")

        self.team.add_member(self.anna)
        second_team.add_member(self.anna)

        self.assertEqual(len(self.anna.teams), 2)

    def test_total_salary(self):
        self.team.add_member(self.anna)
        self.team.add_member(Employee("Іван", 20000))

        self.assertEqual(self.team.total_salary(), 50000)

    def test_empty_team(self):
        self.assertEqual(self.team.total_salary(), 0)

    def test_invalid_member(self):
        with self.assertRaises(TypeError):
            self.team.add_member("Анна")


if __name__ == "__main__":
    unittest.main()
