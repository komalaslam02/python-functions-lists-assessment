"""
Class Marks Analyzer
Topic: Lists (append, loops, len, sum, max, min, sorted)

Analyses the marks of a whole class.
"""

import math

PASS_MARK = 50


def get_class_size():
    """Ask for the number of students until a whole number of at least 1 is entered."""
    while True:
        try:
            size = int(input("How many students are in the class? ").strip())
        except ValueError:
            print("  Error: please enter a whole number.")
            continue
        if size < 1:
            print("  Error: class must have at least 1 student.")
        else:
            return size


def get_valid_name(position):
    """Ask for a student name until it is not empty and return it cleaned."""
    while True:
        name = input(f"Student {position} name: ").strip().title()
        if name == "":
            print("  Error: name cannot be empty.")
        else:
            return name


def get_valid_marks(name):
    """Ask for one student's marks until a number between 0 and 100 is entered."""
    while True:
        text = input(f"Marks of {name} (0-100): ").strip()
        try:
            marks = float(text)
        except ValueError:
            print("  Error: please enter a valid number.")
            continue
        if not math.isfinite(marks):  # rejects nan, inf and -inf
            print("  Error: marks must be a real number (nan and inf are not allowed).")
            continue
        if marks < 0 or marks > 100:
            print("  Error: marks must be between 0 and 100.")
        else:
            return marks


def names_with_marks(names, marks, target):
    """Return the list of student names whose marks are equal to target."""
    result = []
    for i in range(len(marks)):
        if marks[i] == target:
            result.append(names[i])
    return result


def main():
    print("=" * 46)
    print("          CLASS MARKS ANALYZER")
    print("=" * 46)

    count = get_class_size()
    names = []   # student names
    marks = []   # marks, same position as the name

    for position in range(1, count + 1):
        name = get_valid_name(position)
        names.append(name)
        marks.append(get_valid_marks(name))

    # ---- Calculations ----
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)
    top_students = names_with_marks(names, marks, highest)
    bottom_students = names_with_marks(names, marks, lowest)

    passed = 0
    failed = 0
    above_average = []
    for i in range(len(marks)):
        if marks[i] >= PASS_MARK:
            passed += 1
        else:
            failed += 1
        if marks[i] > average:
            above_average.append(names[i])

    # Pair marks with names, then sort from highest to lowest
    ranking = sorted(zip(marks, names), key=lambda pair: pair[0], reverse=True)

    # ---- Report ----
    print("\n" + "=" * 46)
    print("             CLASS REPORT")
    print("=" * 46)
    print(f"Total students : {len(marks)}")
    print(f"Class average  : {average:.2f}")
    print(f"Highest marks  : {highest:.1f} ({', '.join(top_students)})")
    print(f"Lowest marks   : {lowest:.1f} ({', '.join(bottom_students)})")
    print(f"Passed (>= {PASS_MARK}) : {passed}")
    print(f"Failed (< {PASS_MARK})  : {failed}")

    print("\nStudents above class average:")
    if above_average:
        for name in above_average:
            print(f"  - {name}")
    else:
        print("  None")

    print("\nMarks sorted from highest to lowest:")
    for position, (mark, name) in enumerate(ranking, start=1):
        print(f"  {position}. {name:<15} {mark:>6.1f}")
    print("=" * 46)


if __name__ == "__main__":
    main()
