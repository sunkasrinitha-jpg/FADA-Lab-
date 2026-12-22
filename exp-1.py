import csv
import json
from pathlib import Path

try:
    BASE_DIR = Path(__file__).resolve().parent
except NameError:
    BASE_DIR = Path.cwd()

CSV_FILE = BASE_DIR / "students.csv"
JSON_FILE = BASE_DIR / "supplementary.json"
OUTPUT_FILE = BASE_DIR / "combined_results.json"


def create_sample_files():
    if not CSV_FILE.exists():
        rows = [
            ["name", "python", "maths", "english"],
            ["S. Srinitha", 92, 90, 91],
            ["Anu", 85, 82, 84],
            ["Latha", 72, 70, 75],
            ["Rahul", 65, 68, 66]
        ]

        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

    if not JSON_FILE.exists():
        data = {
            "college": "Malla Reddy Technical Campus",
            "subject": "FADA Lab",
            "academic_year": "2026-2027"
        }

        with JSON_FILE.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)


def calculate_grade(total):
    if total >= 270:
        return "A"
    elif total >= 240:
        return "B"
    elif total >= 210:
        return "C"
    else:
        return "D"


def read_student_records():
    students = []

    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            marks = [
                int(row["python"]),
                int(row["maths"]),
                int(row["english"])
            ]

            total = sum(marks)

            name = row["name"]

            if name.strip().lower() == "siddhartha":
                name = "S. Srinitha"

            students.append({
                "name": name,
                "marks": marks,
                "total": total,
                "grade": calculate_grade(total)
            })

    return students


def read_supplementary_data():
    with JSON_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    create_sample_files()

    students = read_student_records()
    extra_data = read_supplementary_data()

    result = {
        "prepared_by": "S. SRINITHA",
        "students": students,
        "supplementary_data": extra_data
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    print("STUDENT MARKS REPORT - S. SRINITHA")
    print("-" * 42)

    for student in students:
        print(
            f'{student["name"]:<16} '
            f'Total: {student["total"]:<3} '
            f'Grade: {student["grade"]}'
        )

    print("-" * 42)
    print(f'Supplementary data loaded: {extra_data["college"]}')
    print(f"Saved combined JSON file: {OUTPUT_FILE.name}")


if __name__ == "__main__":
    main()