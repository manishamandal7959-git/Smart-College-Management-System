"""
SMART COLLEGE MANAGEMENT SYSTEM
Python Mini Project

Features:
1. Add Student
2. Display All Students
3. Search Student
4. Mark Attendance
5. Update Fee Payment
6. Exit
"""

import json
import math
import os

DATA_FILE = "students.json"
MAX_STUDENTS = 100


def load_students():
    """Load student records from JSON file."""
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)

        if isinstance(records, list):
            return records

        print("Warning: Invalid data format.")
        return []

    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read saved records.")
        return []


def save_students(students):
    """Save student records."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
        return True

    except OSError:
        print("Error: Records could not be saved.")
        return False


def get_non_empty_text(message):
    """Accept non-empty text."""
    while True:
        value = input(message).strip()

        if value:
            return value

        print("This field cannot be empty.")


def get_integer(message, minimum=None, maximum=None):
    """Accept a valid integer."""
    while True:
        try:
            value = int(input(message))

            if minimum is not None and value < minimum:
                print("Value must be at least", minimum)

            elif maximum is not None and value > maximum:
                print("Value must not exceed", maximum)

            else:
                return value

        except ValueError:
            print("Please enter a valid whole number.")


def get_money(message, allow_zero=True):
    """Accept a valid fee amount."""
    while True:
        try:
            value = float(input(message))

            if not math.isfinite(value):
                print("Enter a valid amount.")

            elif value < 0 or (not allow_zero and value == 0):
                print("Enter an amount greater than zero.")

            else:
                return round(value, 2)

        except ValueError:
            print("Please enter a valid number.")


def find_student(students, student_id):
    """Find student using student ID."""
    for student in students:
        if student["student_id"].lower() == student_id.lower():
            return student

    return None


def add_student(students):
    """Add a new student."""

    if len(students) >= MAX_STUDENTS:
        print("Maximum student limit reached.")
        return

    print("\n--- ADD STUDENT ---")

    student_id = get_non_empty_text("Enter student ID: ")

    if find_student(students, student_id) is not None:
        print("This student ID already exists.")
        return

    name = get_non_empty_text("Enter student name: ")
    course = get_non_empty_text("Enter course / department: ")
    semester = get_integer("Enter semester (1-12): ", 1, 12)
    total_fee = get_money("Enter total fee: ")

    student = {
        "student_id": student_id,
        "name": name,
        "course": course,
        "semester": semester,
        "present_days": 0,
        "absent_days": 0,
        "total_fee": total_fee,
        "paid_fee": 0.0
    }

    students.append(student)

    if save_students(students):
        print("\nStudent added successfully.")


def display_students(students):
    """Display all student records."""

    print("\n--- ALL STUDENT RECORDS ---")

    if not students:
        print("No student records found.")
        return

    print("-" * 80)

    print("{:<18} {:<24} {:<18} {:<8} {:>10}".format(
        "STUDENT ID", "NAME", "COURSE", "SEMESTER", "PAID FEE"
    ))

    print("-" * 80)

    for student in students:
        print("{:<18} {:<24} {:<18} {:<8} {:>10.2f}".format(
            student["student_id"][:18],
            student["name"][:24],
            student["course"][:18],
            student["semester"],
            student["paid_fee"]
        ))

    print("-" * 80)


def search_student(students):
    """Search for a student."""

    print("\n--- SEARCH STUDENT ---")

    student_id = get_non_empty_text("Enter student ID to search: ")

    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    remaining_fee = student["total_fee"] - student["paid_fee"]

    print("\nStudent found:")
    print("Student ID   :", student["student_id"])
    print("Name         :", student["name"])
    print("Course       :", student["course"])
    print("Semester     :", student["semester"])
    print("Present days :", student["present_days"])
    print("Absent days  :", student["absent_days"])
    print("Total fee    : Rs.", format(student["total_fee"], ".2f"))
    print("Paid fee     : Rs.", format(student["paid_fee"], ".2f"))
    print("Remaining fee: Rs.", format(remaining_fee, ".2f"))


def mark_attendance(students):
    """Mark student attendance."""

    print("\n--- MARK ATTENDANCE ---")

    student_id = get_non_empty_text("Enter student ID: ")

    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    status = input("Enter P for Present or A for Absent: ").strip().upper()

    if status == "P":
        student["present_days"] += 1
        print("Attendance marked as PRESENT.")

    elif status == "A":
        student["absent_days"] += 1
        print("Attendance marked as ABSENT.")

    else:
        print("Invalid choice. Enter P or A.")
        return

    save_students(students)


def update_fee(students):
    """Update student fee payment."""

    print("\n--- UPDATE FEE PAYMENT ---")

    student_id = get_non_empty_text("Enter student ID: ")

    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    remaining_fee = student["total_fee"] - student["paid_fee"]

    print("Remaining fee: Rs.", format(remaining_fee, ".2f"))

    amount = get_money("Enter amount received: ", allow_zero=False)

    if amount > remaining_fee:
        print("Payment exceeds remaining fee. No change was made.")
        return

    student["paid_fee"] = round(student["paid_fee"] + amount, 2)

    if save_students(students):
        print("Fee payment updated successfully.")
        print(
            "New remaining fee: Rs.",
            format(student["total_fee"] - student["paid_fee"], ".2f")
        )


def show_menu():
    """Display main menu."""

    print("\n" + "=" * 48)
    print("       SMART COLLEGE MANAGEMENT SYSTEM")
    print("=" * 48)

    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Mark Attendance")
    print("5. Update Fee Payment")
    print("6. Exit")

    print("-" * 48)


def main():
    """Main program."""

    students = load_students()

    while True:
        show_menu()

        choice = get_integer("Enter your choice (1-6): ", 1, 6)

        if choice == 1:
            add_student(students)

        elif choice == 2:
            display_students(students)

        elif choice == 3:
            search_student(students)

        elif choice == 4:
            mark_attendance(students)

        elif choice == 5:
            update_fee(students)

        elif choice == 6:
            save_students(students)
            print("\nThank you for using the Smart College Management System.")
            break


if __name__ == "__main__":
    main()
