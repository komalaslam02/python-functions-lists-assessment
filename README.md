# Python Functions, Strings & Lists Assessment

## 1. Project Title and Overview
**Python Functions, Strings & Lists Assessment** contains two console programs that practise functions, string handling and lists in Python.

| Program | Topic |
|---|---|
| `result_card_generator.py` | Functions (`def`, parameters, `return`) and strings |
| `class_marks_analyzer.py` | Lists (`append()`, loops, `len()`, `sum()`, `max()`, `min()`, `sorted()`) |

## 2. Description of Both Programs

### Task 1: Student Result Card Generator
Creates a result card for one student. It asks for the name, roll number and marks in 5 subjects (English, Mathematics, Science, Computer, Urdu).

- Name is cleaned with `.strip()` and `.title()` (extra spaces between words are also removed).
- Roll number must contain digits only (`.isdigit()`).
- Marks must be between 0 and 100, otherwise the program asks again.
- Grades: 90+ **A+**, 80-89 **A**, 70-79 **B**, 60-69 **C**, 50-59 **D**, below 50 **Fail**.
- **Result rule:** Fail if any subject is below 40, whatever the percentage. A percentage below 50 is also Fail. Otherwise Pass.
- Prints a neat result card with subject marks, total, percentage (2 decimals), grade and Pass/Fail.

Functions written: `get_valid_marks(subject)`, `calculate_percentage(total, max_total)`, `get_grade(percentage)`, `format_name(name)`, plus `get_valid_name()`, `get_valid_roll_number()`, `get_result()`, `print_result_card()` and `main()`.

### Task 2: Class Marks Analyzer
Analyses the marks of a whole class.

- Asks how many students are in the class.
- Stores names in one list and marks in another using `append()`.
- Every mark is validated (0-100) and re-asked on wrong input.
- Shows class average, highest and lowest marks and **who** scored them (all students are listed if there is a tie).
- Counts students who passed (50 or more) and failed.
- Lists students above the class average.
- Prints marks sorted from highest to lowest, with names.

Functions written: `get_class_size()`, `get_valid_name(position)`, `get_valid_marks(name)`, `names_with_marks(names, marks, target)` and `main()`.

## 3. Python Concepts Used
- Functions: `def`, parameters, `return`, one-line comments for each function
- Constants and variables
- `input()`, `print()` and f-strings with alignment and formatting (`:<20`, `:>10.1f`, `:.2f`)
- String methods: `.strip()`, `.title()`, `.split()`, `.join()`, `.isdigit()`
- Lists: creating, `append()`, indexing, looping
- Built-in functions: `len()`, `sum()`, `max()`, `min()`, `sorted()`, `zip()`, `enumerate()`
- `for` loops with `range()` and `while` loops for re-asking input
- Conditions: `if`, `elif`, `else`
- Arithmetic operators
- Exception handling: `try` / `except ValueError`
- Input validation, including rejecting `nan` and `inf` with `math.isfinite()`
- `if __name__ == "__main__"`

## 4. How to Run
Requires Python 3.6 or later.

```bash
git clone https://github.com/komalaslam02/python-functions-lists-assessment.git
cd python-functions-lists-assessment

python result_card_generator.py
python class_marks_analyzer.py
```
(Use `python3` instead of `python` on Linux/macOS.)

## 5. Sample Input and Output

### Program 1: Result Card Generator
```
Enter student name:   ayesha   KHAN
Enter roll number (digits only): 1023
Enter marks for English (0-100): 95
Enter marks for Mathematics (0-100): 92
Enter marks for Science (0-100): 88
Enter marks for Computer (0-100): 97
Enter marks for Urdu (0-100): 91

==========================================
          STUDENT RESULT CARD
==========================================
Name        : Ayesha Khan
Roll Number : 1023
------------------------------------------
Subject                  Marks    Out of
------------------------------------------
English                   95.0       100
Mathematics               92.0       100
Science                   88.0       100
Computer                  97.0       100
Urdu                      91.0       100
------------------------------------------
Total                    463.0       500
Percentage  : 92.60%
Grade       : A+
Result      : Pass
==========================================
```

### Program 2: Class Marks Analyzer
```
How many students are in the class? 5
Student 1 name: ali
Marks of Ali (0-100): 78
Student 2 name: sara
Marks of Sara (0-100): 92.5
Student 3 name: bilal
Marks of Bilal (0-100): 45
Student 4 name: hina
Marks of Hina (0-100): 60
Student 5 name: zain
Marks of Zain (0-100): 33

==============================================
             CLASS REPORT
==============================================
Total students : 5
Class average  : 61.70
Highest marks  : 92.5 (Sara)
Lowest marks   : 33.0 (Zain)
Passed (>= 50) : 3
Failed (< 50)  : 2

Students above class average:
  - Ali
  - Sara

Marks sorted from highest to lowest:
  1. Sara              92.5
  2. Ali               78.0
  3. Hina              60.0
  4. Bilal             45.0
  5. Zain              33.0
==============================================
```

## 6. Unit Cases & Test Case along with Test Result

### Program 1: `result_card_generator.py`

| # | Test Case | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| 1 | Top grade, name cleaning | `  ayesha   KHAN `, roll 1023, marks 95, 92, 88, 97, 91 | Name "Ayesha Khan", 92.60%, A+, Pass | Same | Pass |
| 2 | Grade boundary (80%) | Bilal Ahmed, roll 55, marks 85, 78, 82, 80, 75 | 80.00%, grade A, Pass | Same | Pass |
| 3 | Low percentage, all subjects above 40 | Sara Malik, roll 77, marks 45, 52, 58, 49, 51 | 51.00%, grade D, Pass | Same | Pass |
| 4 | One subject below 40 | Usman Ali, roll 8, marks 90, 95, 35, 92, 96 | 81.60%, grade A, **Fail** | Same | Pass |
| 5 | Exactly 40 in all subjects | Zain, roll 12, marks 40 x 5 | 40.00%, grade Fail, Fail | Same | Pass |
| 6 | Empty name | (blank) then `hina raza` | Error, then ask again | "name cannot be empty" | Pass |
| 7 | Roll number with letters | `12a` | Error, ask again | "digits only" message | Pass |
| 8 | Negative roll number | `-4` | Error, ask again | "digits only" message | Pass |
| 9 | Roll number with spaces around | ` 99` | Accepted as 99 | Roll Number: 99 | Pass |
| 10 | Marks above 100 | `101` | Error, ask again | "between 0 and 100" | Pass |
| 11 | Non-numeric marks | `abc` | Error, ask again | "enter a valid number" | Pass |
| 12 | Negative marks | `-1` | Error, ask again | "between 0 and 100" | Pass |
| 13 | Valid marks after errors | 60, 70, 65, 75, 80 | 70.00%, grade B, Pass | Same | Pass |
| 14 | Non-finite marks | `nan`, `inf`, `-inf`, then `85` | Error each time, then 85 accepted | "nan and inf are not allowed" x3, 85 accepted | Pass |

### Program 2: `class_marks_analyzer.py`

| # | Test Case | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| 1 | Normal class of 5 | Ali 78, Sara 92.5, Bilal 45, Hina 60, Zain 33 | Avg 61.70, high Sara, low Zain, 3 pass, 2 fail | Same | Pass |
| 2 | Above-average list | Same as above | Ali, Sara | Ali, Sara | Pass |
| 3 | Sorted high to low | Same as above | Sara, Ali, Hina, Bilal, Zain | Same | Pass |
| 4 | All marks equal | Ali, Sara, Bilal all 80 | Avg 80.00, all tied, above-average "None" | Same | Pass |
| 5 | Ties for highest and lowest | Ali 90, Sara 90, Bilal 40, Hina 40 | High: Ali, Sara. Low: Bilal, Hina. 2 pass, 2 fail | Same | Pass |
| 6 | One student, boundary mark 50 | Omar 50 | Passed 1, failed 0 | Same | Pass |
| 7 | Invalid class size | `0`, `abc`, `-3`, then `2` | Errors, then accepted | Errors shown, 2 accepted | Pass |
| 8 | Empty student name | (blank) then `ali` | Error, ask again | "name cannot be empty" | Pass |
| 9 | Invalid marks | `101`, `-5`, `xyz`, then `70` | Errors, then accepted | Errors shown, 70 accepted | Pass |
| 10 | Non-finite marks | `nan`, `NaN`, `inf`, `-inf`, `infinity`, then `70` | Error each time, then 70 accepted; average stays a real number (75.00) | Same | Pass |

**Overall result: all 24 test cases passed.**

## 7. Author Details
- **Name:** Komal Aslam
- **Git UserName:** komalaslam02
- **Email:** your-email@example.com
