#Kelvin Henderson
#CIS261
#WK10 VIBE Coding

import sys
import tty
import termios

DATA_FILE = "student_grades.txt"


# Calculate student average
def calculate_average(test1, test2, test3):
    return (test1 + test2 + test3) / 3


# Calculate letter grade
def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# Validate test scores
def get_score(prompt):
    while True:
        try:
            score = float(input(prompt))
            if 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


# Load student records
def load_students():
    students = []

    try:
        with open(DATA_FILE, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 7:
                    students.append({
                        "name": data[0],
                        "id": data[1],
                        "test1": float(data[2]),
                        "test2": float(data[3]),
                        "test3": float(data[4]),
                        "average": float(data[5]),
                        "grade": data[6]
                    })

        print(f"Loaded {len(students)} student record(s).")

    except FileNotFoundError:
        print("No existing student records found.")

    except (OSError, ValueError) as error:
        print("Error loading records:", error)

    return students


# Save student records
def save_students(students):
    try:
        with open(DATA_FILE, "w") as file:
            for student in students:
                file.write(
                    f"{student['name']}|"
                    f"{student['id']}|"
                    f"{student['test1']:.2f}|"
                    f"{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|"
                    f"{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )

        print(f"Saved {len(students)} student record(s) to file.")
        return True

    except OSError as error:
        print("Error saving records:", error)
        return False


# Add a new student
def add_student(students):
    print("\n" + "=" * 65)
    print("ADD NEW STUDENT")
    print("=" * 65)

    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    if not name or not student_id or "|" in name or "|" in student_id:
        print("Invalid student name or ID.")
        return

    test1 = get_score("Enter Test 1 score: ")
    test2 = get_score("Enter Test 2 score: ")
    test3 = get_score("Enter Test 3 score: ")

    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade
    }

    students.append(student)

    print(f"\nAdded student: {name} (ID: {student_id})")
    print(f"Average: {average:.2f} | Grade: {grade}")


# Display all students
def display_students(students):
    print("\n" + "=" * 85)
    print("ALL STUDENT RECORDS")
    print("=" * 85)

    if not students:
        print("No student records found.")
        return

    print(
        f"{'Name':<20}{'ID':<10}"
        f"{'Test 1':>10}{'Test 2':>10}"
        f"{'Test 3':>10}{'Average':>10}"
        f"{'Grade':>10}"
    )

    print("-" * 85)

    for student in students:
        print(
            f"{student['name']:<20}"
            f"{student['id']:<10}"
            f"{student['test1']:>10.2f}"
            f"{student['test2']:>10.2f}"
            f"{student['test3']:>10.2f}"
            f"{student['average']:>10.2f}"
            f"{student['grade']:>10}"
        )

    print("-" * 85)
    print(f"Total students: {len(students)}")


# Search for a student by name
def search_student(students):
    print("\n" + "=" * 65)
    print("SEARCH STUDENT")
    print("=" * 65)

    name = input("Enter student name to search: ").strip()
    found = False

    for student in students:
        if student["name"].lower() == name.lower():
            print("\nFound student:")
            print(f"Name: {student['name']}")
            print(f"ID: {student['id']}")
            print(f"Test 1: {student['test1']:.2f}")
            print(f"Test 2: {student['test2']:.2f}")
            print(f"Test 3: {student['test3']:.2f}")
            print(f"Average: {student['average']:.2f}")
            print(f"Grade: {student['grade']}")
            found = True

    if not found:
        print(f"No student found with name: {name.lower()}")


# Calculate class statistics
def class_statistics(students):
    print("\n" + "=" * 65)
    print("CLASS STATISTICS")
    print("=" * 65)

    if not students:
        print("No student records found.")
        return

    highest = max(students, key=lambda s: s["average"])
    lowest = min(students, key=lambda s: s["average"])

    class_average = sum(
        student["average"] for student in students
    ) / len(students)

    print(f"Class Average: {class_average:.2f}")
    print(f"Highest Average: {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest Average: {lowest['average']:.2f} ({lowest['name']})")

    print("\nGrade Distribution:")

    for grade in ["A", "B", "C", "D", "F"]:
        count = sum(
            1 for student in students
            if student["grade"] == grade
        )

        if count > 0:
            print(f"{grade}: {count} student(s)")


# Allow the ESC key to exit the program
def get_menu_choice():
    prompt = "Select an option (1-5) or press ESC to exit: "

    if not sys.stdin.isatty():
        return input(prompt).strip()

    print(prompt, end="", flush=True)

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)

    try:
        tty.setcbreak(fd)
        choice = sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

    if choice == "\x1b":
        print("ESC")
    else:
        print(choice)

    return choice


# Main program
def main():
    students = load_students()

    print("\n" + "=" * 65)
    print("WELCOME TO STUDENT GRADE CALCULATOR")
    print("=" * 65)

    while True:
        print("\n" + "=" * 65)
        print("STUDENT GRADE CALCULATOR")
        print("=" * 65)
        print("1. Add New Student")
        print("2. Display All Students")
        print("3. Search Student by Name")
        print("4. View Class Statistics")
        print("5. Save and Exit (or press ESC)")
        print("=" * 65)

        choice = get_menu_choice()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            class_statistics(students)

        elif choice in ("5", "\x1b", "ESC", "esc"):
            print("\nSaving records...")

            if save_students(students):
                print("Thank you for using Student Grade Calculator!")
                break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()