# Python Lab 3 (CSE101-2) — Zosima

Programming for Problem-solving using Python 2-sec-E (Instructor: Dr Ravinder Beniwal).
Topics: Functions, OOP, File Handling, Exception Handling.
Status at prep time (Sun 29 Nov 2026, ~17:39 IST): Live, Not started, closes tonight ~11:45 PM IST.
Submission: source code through a GitHub repository (per the Lab 3 description).

6 questions, each Coding, MEDIUM, 5 marks — 30 marks total.

| Folder | Question | Entry function |
|--------|----------|----------------|
| FPL13 | Student Class with Encapsulation | `display_student(name, roll, marks)` |
| FPL14 | Employee Payroll Using Inheritance and Polymorphism | `display_payroll(employee_type, name, salary)` |
| FPL15 | Comprehension, Lambda and Generator Practice | `process_numbers(numbers, k)` |
| FPL16 | Multi-Format File Persistence with Exception Handling | `save_student_record(name, age_text, score_text)` |
| FPL17 | CSV Student Marks Report | `generate_marks_report(records)` |
| FPL18 | Inventory Manager with Custom Exception | `process_inventory(initial_stock, operations)` |

## Folder structure

Each question folder contains:

- `fplNN.py` — the solution
- `test_fplNN.py` — test harness (imports the solution and calls the entry function)
- `input1.txt`, `input2.txt`, `input3.txt` — test inputs (both question examples + one edge case)
- `expected_output1.txt`, `expected_output2.txt`, `expected_output3.txt` — expected outputs
- `output1.txt`, `output2.txt`, `output3.txt` — actual saved outputs from the test run
- `README.md` — what the program does and how to run its test

`lab3-questions.md` holds the full question text as read live from the Zosima manual.

## How the solutions are written

- No comments or docstrings in the solution code.
- No `input()`, no stdin reading, no `main()`, no module-level calls. A hidden wrapper on Zosima handles input reading and calls the entry function; each solution only defines the required function plus its classes/helpers.
- Each entry function prints exactly the required output (exact strings, two-decimal formatting, no extra messages).

## Test results

All 18 tests pass (3 per question: both examples from the question + 1 edge case). Every saved output is byte-identical to its expected output (verified with `cmp`).

- FPL13: example1 PASS, example2 PASS, edge (all marks exactly 40, Pass at boundary) PASS
- FPL14: example1 PASS, example2 PASS, edge (decimal salary 42500.50 → 51000.60) PASS
- FPL15: example1 PASS, example2 PASS, edge (single number, no even numbers, k = 1) PASS
- FPL16: example1 PASS (student.txt/csv/json contents verified), example2 PASS (invalid score, no files created), edge (age 0, no files created) PASS
- FPL17: example1 PASS (marks.csv verified), example2 PASS (marks.csv verified), edge (topper tie → first from input) PASS
- FPL18: example1 PASS, example2 PASS, edge (sell exactly the available stock) PASS

FPL16 and FPL17 tests run in temporary directories so `student.txt`, `student.csv`, `student.json` and `marks.csv` never pollute the solution folders; the temp dirs are cleaned up after each run.

## Run all tests

```
for q in FPL13 FPL14 FPL15 FPL16 FPL17 FPL18; do (cd $q && python3 test_${q,,}.py); done
```

## Warning

These solutions follow the manual/pre-session question text. Zosima re-draws question variants inside a started session (Lab 4's live FPL19 differed from its manual) — verify the live session questions against these solutions before submitting.
