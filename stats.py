import csv
import sys


def as_number(value):
    if value is None:
        return None
    text = str(value).strip()
    if text == "":
        return None
    try:
        return int(float(text))
    except ValueError:
        return None


def read_vacancies(file_name):
    result = []
    with open(file_name, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            result.append(row)
    return result


def salary_middle(row):
    salary_from = as_number(row.get("salary_from"))
    salary_to = as_number(row.get("salary_to"))

    if salary_from is None and salary_to is None:
        return None
    if salary_from is None:
        return salary_to
    if salary_to is None:
        return salary_from
    return int((salary_from + salary_to) / 2)


def print_salary(rows):
    salaries = []
    for row in rows:
        middle = salary_middle(row)
        if middle is not None:
            salaries.append(middle)

    if len(salaries) == 0:
        print("Зарплаты не указаны")
        return

    print("Средняя зарплата:", int(sum(salaries) / len(salaries)))
    print("Минимум:", min(salaries))
    print("Максимум:", max(salaries))


def print_cities(rows):
    counts = {}
    for row in rows:
        city = row.get("city", "").strip()
        if city == "":
            city = "не указан"
        if city not in counts:
            counts[city] = 0
        counts[city] += 1

    print()
    print("Города:")
    for city, count in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        print(city, "-", count)


def print_skills(rows):
    counts = {}
    for row in rows:
        text = row.get("skills", "")
        parts = text.split(",")
        for part in parts:
            skill = part.strip().lower()
            if skill == "":
                continue
            if skill not in counts:
                counts[skill] = 0
            counts[skill] += 1

    print()
    print("Навыки:")
    for skill, count in sorted(counts.items(), key=lambda x: x[1], reverse=True)[:10]:
        print(skill, "-", count)


def print_python_titles(rows):
    print()
    print("Похожие на python:")
    for row in rows:
        title = row.get("title", "")
        skills = row.get("skills", "")
        text = (title + " " + skills).lower()
        if "python" in text:
            print("-", title, "/", row.get("city", ""))


def main():
    if len(sys.argv) < 2:
        print("Укажите csv файл")
        return

    try:
        rows = read_vacancies(sys.argv[1])
    except FileNotFoundError:
        print("Файл не найден")
        return

    print("Вакансий:", len(rows))
    print_salary(rows)
    print_cities(rows)
    print_skills(rows)
    print_python_titles(rows)


if __name__ == "__main__":
    main()
