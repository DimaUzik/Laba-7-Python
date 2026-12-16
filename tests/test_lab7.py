"""Юніт-тести для Лабораторної роботи № 7."""
import os
import tempfile
import unittest

from src.lab7 import (filter_by_position, print_table, read_employees,
                      top_paid, write_employees)

CSV = ("Прізвище,Ім'я,Посада,Зарплата\n"
       "Іванов,Іван,Менеджер,50000\n"
       "Петров,Петро,Програміст,60000\n"
       "Сидоренко,Олена,Дизайнер,55000\n")


class TestLab7(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    def make(self, text, name="data.csv"):
        path = os.path.join(self.dir.name, name)
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)
        return path

    def test_read(self):
        employees = read_employees(self.make(CSV))
        self.assertEqual(len(employees), 3)
        self.assertEqual(employees[1]["Зарплата"], 60000)

    def test_read_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            read_employees(os.path.join(self.dir.name, "немає.csv"))

    def test_read_bad_salary(self):
        with self.assertRaises(ValueError):
            read_employees(self.make("h\nІванов,Іван,Менеджер,багато\n"))

    def test_read_bad_columns(self):
        with self.assertRaises(ValueError):
            read_employees(self.make("h\nІванов,Іван\n"))

    def test_filter(self):
        employees = read_employees(self.make(CSV))
        self.assertEqual(len(filter_by_position(employees, "програміст")), 1)
        self.assertEqual(filter_by_position(employees, "Тестувальник"), [])

    def test_write(self):
        employees = read_employees(self.make(CSV))
        out = os.path.join(self.dir.name, "out.txt")
        write_employees(out, filter_by_position(employees, "Менеджер"))
        with open(out, encoding="utf-8") as file:
            self.assertEqual(file.read(), "Іванов,Іван,Менеджер,50000\n")

    def test_top_paid(self):
        employees = read_employees(self.make(CSV))
        self.assertEqual(top_paid(employees)["Прізвище"], "Петров")

    def test_top_paid_empty(self):
        with self.assertRaises(ValueError):
            top_paid([])

    def test_print_table(self):
        import io
        from contextlib import redirect_stdout
        out = io.StringIO()
        with redirect_stdout(out):
            print_table(read_employees(self.make(CSV)))
        self.assertIn("Прізвище", out.getvalue())
        self.assertIn("Сидоренко", out.getvalue())


if __name__ == "__main__":
    unittest.main()
