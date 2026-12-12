"""
Student Result Card Generator
Topic: Functions (def, parameters, return) and strings

Creates a result card for one student from the marks of 5 subjects.
"""

import math

SUBJECTS = ["English", "Mathematics", "Science", "Computer", "Urdu"]
MAX_MARKS_PER_SUBJECT = 100
SUBJECT_PASS_MARK = 40      # any subject below this means Fail
OVERALL_PASS_PERCENT = 50   # percentage below this is the "Fail" grade


def get_valid_name():
    """Ask for the student name until it is not empty, then clean it."""
    while True:
        raw_name = input("Enter student name: ")
        if raw_name.strip() == "":
            print("  Error: name cannot be empty.")
        else:
            return format_name(raw_name)


def format_name(name):
    """Remove extra spaces and make each word start with a capital letter."""
    cleaned = name.strip()                 # remove spaces from both ends
    cleaned = " ".join(cleaned.split())    # keep only one space between words
    return cleaned.title()


def get_valid_roll_number():
    """Ask for a roll number until it contains digits only."""
    while True:
        roll = input("Enter roll number (digits only): ").strip()
        if roll.isdigit():
            return roll
        print("  Error: roll number must contain digits only (no letters, spaces or signs).")


def get_valid_marks(subject):
    """Ask for marks of one subject until a number between 0 and 100 is entered."""
    while True:
        text = input(f"Enter marks for {subject} (0-100): ").strip()
        try:
            marks = float(text)
        except ValueError:
            print("  Error: please enter a valid number.")
            continue
        if not math.isfinite(marks):  # rejects nan, inf and -inf
            print("  Error: marks must be a real number (nan and inf are not allowed).")
            continue
        if marks < 0 or marks > MAX_MARKS_PER_SUBJECT:
            print("  Error: marks must be between 0 and 100.")
        else:
            return marks


def calculate_percentage(total, max_total):
    """Return the percentage obtained from total marks out of max_total."""
    return (total / max_total) * 100


def get_grade(percentage):
    """Return the grade letter for a given percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


def get_result(marks_list, percentage):
    """Return 'Pass' or 'Fail': Fail if any subject is below 40, whatever the percentage."""
    for marks in marks_list:
        if marks < SUBJECT_PASS_MARK:
            return "Fail"
    if percentage < OVERALL_PASS_PERCENT:
        return "Fail"
    return "Pass"


def print_result_card(name, roll, marks_list, total, max_total, percentage, grade, result):
    """Print the formatted result card."""
    print("\n" + "=" * 42)
    print("          STUDENT RESULT CARD")
    print("=" * 42)
    print(f"Name        : {name}")
    print(f"Roll Number : {roll}")
    print("-" * 42)
    print(f"{'Subject':<20}{'Marks':>10}{'Out of':>10}")
    print("-" * 42)
    for subject, marks in zip(SUBJECTS, marks_list):
        print(f"{subject:<20}{marks:>10.1f}{MAX_MARKS_PER_SUBJECT:>10}")
    print("-" * 42)
    print(f"{'Total':<20}{total:>10.1f}{max_total:>10}")
    print(f"Percentage  : {percentage:.2f}%")
    print(f"Grade       : {grade}")
    print(f"Result      : {result}")
    print("=" * 42)


def main():
    print("=" * 42)
    print("      STUDENT RESULT CARD GENERATOR")
    print("=" * 42)

    name = get_valid_name()
    roll = get_valid_roll_number()

    # Collect marks of all 5 subjects
    marks_list = []
    for subject in SUBJECTS:
        marks_list.append(get_valid_marks(subject))

    total = sum(marks_list)
    max_total = len(SUBJECTS) * MAX_MARKS_PER_SUBJECT
    percentage = calculate_percentage(total, max_total)
    grade = get_grade(percentage)
    result = get_result(marks_list, percentage)

    print_result_card(name, roll, marks_list, total, max_total, percentage, grade, result)


if __name__ == "__main__":
    main()
