"""
Лабораторна робота № 7. Читання та запис даних у файли.
Варіант 13: робота з CSV файлом співробітників employees.csv.
"""
import csv
import os

HEADERS = ["Прізвище", "Ім'я", "Посада", "Зарплата"]


def read_employees(filename):
    """
    Читає CSV файл зі співробітниками.

    Args:
        filename: Ім'я CSV файлу (перший рядок з заголовками пропускається).

    Returns:
        Список словників з ключами Прізвище, Ім'я, Посада, Зарплата.

    Raises:
        FileNotFoundError: Якщо файл не знайдено.
        ValueError: Якщо рядок має неправильний формат або зарплата не число.
    """
    employees = []
    with open(filename, "r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)
        for number, row in enumerate(reader, start=2):
            if not row:
                continue
            if len(row) != 4:
                raise ValueError(f"Рядок {number}: очікується 4 поля, а їх {len(row)}")
            surname, name, position, salary = (item.strip() for item in row)
            try:
                salary = int(salary)
            except ValueError:
                raise ValueError(f"Рядок {number}: зарплата '{salary}' не є числом")
            employees.append(
                {"Прізвище": surname, "Ім'я": name, "Посада": position, "Зарплата": salary}
            )
    return employees


def print_table(employees):
    """Виводить список співробітників у вигляді таблиці із заголовками."""
    rows = [[str(e[h]) for h in HEADERS] for e in employees]
    widths = [max(len(h), *(len(r[i]) for r in rows)) if rows else len(h)
              for i, h in enumerate(HEADERS)]
    line = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    print(line)
    print("| " + " | ".join(h.ljust(w) for h, w in zip(HEADERS, widths)) + " |")
    print(line)
    for row in rows:
        print("| " + " | ".join(c.ljust(w) for c, w in zip(row, widths)) + " |")
    print(line)


def filter_by_position(employees, position):
    """Повертає співробітників із вказаною посадою (без урахування регістру)."""
    wanted = position.strip().lower()
    return [e for e in employees if e["Посада"].lower() == wanted]


def write_employees(filename, employees):
    """Записує співробітників у текстовий файл, по одному на рядок."""
    with open(filename, "w", encoding="utf-8") as file:
        for e in employees:
            file.write(",".join(str(e[h]) for h in HEADERS) + "\n")


def top_paid(employees):
    """
    Знаходить співробітника з найвищою зарплатою.

    Raises:
        ValueError: Якщо список порожній.
    """
    if not employees:
        raise ValueError("У файлі немає співробітників")
    return max(employees, key=lambda e: e["Зарплата"])


def main():
    """Виконує всі кроки завдання з обробкою помилок."""
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    try:
        employees = read_employees("employees.csv")
        print("Співробітники з файлу employees.csv:")
        print_table(employees)
    except FileNotFoundError:
        print("Помилка: файл employees.csv не знайдено!")
        return
    except ValueError as error:
        print(f"Помилка в даних: {error}")
        return
    except IOError as error:
        print(f"Помилка читання файлу: {error}")
        return

    position = input("Введіть назву посади: ")
    found = filter_by_position(employees, position)
    if not found:
        print(f"Співробітників з посадою '{position}' не знайдено.")
    try:
        write_employees("employees_by_position.txt", found)
        print(f"Записано {len(found)} співробітників у employees_by_position.txt")
    except IOError:
        print("Помилка запису у файл employees_by_position.txt")

    filename = input("Введіть ім'я файлу для пошуку найвищої зарплати: ")
    try:
        best = top_paid(read_employees(filename))
        print("Найвища зарплата: " + ", ".join(str(best[h]) for h in HEADERS))
    except FileNotFoundError:
        print(f"Помилка: файл {filename} не знайдено!")
    except ValueError as error:
        print(f"Помилка в даних: {error}")
    except IOError:
        print(f"Помилка читання файлу {filename}")


if __name__ == "__main__":
    main()
