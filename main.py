import csv
from pathlib import Path

FILE = Path("students.csv")
SUBJECTS = ["Python", "Maths", "English"]


def load_students():
    if not FILE.exists():
        return []
    with FILE.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_students(students):
    with FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name"] + SUBJECTS)
        writer.writeheader()
        writer.writerows(students)


def add_student(students):
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    marks = {}
    for subject in SUBJECTS:
        while True:
            try:
                score = float(input(f"{subject} marks (0-100): "))
                if 0 <= score <= 100:
                    marks[subject] = score
                    break
                print("Enter a mark between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    students.append({"name": name, **marks})
    save_students(students)
    print("Student record saved.")


def show_report(students):
    if not students:
        print("No student records yet.")
        return

    print("\n--- STUDENT REPORT ---")
    for student in students:
        scores = [float(student[s]) for s in SUBJECTS]
        total = sum(scores)
        average = total / len(SUBJECTS)
        status = "PASS" if all(mark >= 35 for mark in scores) else "NEEDS IMPROVEMENT"
        print(f"{student['name']}: Total={total:.1f}, Average={average:.1f}, Status={status}")

    best = max(students, key=lambda s: sum(float(s[sub]) for sub in SUBJECTS))
    best_total = sum(float(best[sub]) for sub in SUBJECTS)
    print(f"\nTop student: {best['name']} (Total: {best_total:.1f})")

    print("\nSubject averages:")
    for subject in SUBJECTS:
        average = sum(float(s[subject]) for s in students) / len(students)
        print(f"{subject}: {average:.1f}")


def main():
    students = load_students()
    while True:
        print("\n===== STUDENT PERFORMANCE ANALYZER =====")
        print("1. Add student")
        print("2. View performance report")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_report(students)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
