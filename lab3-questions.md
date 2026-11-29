# Python Lab 3 (CSE101-2) — Questions as read live from Zosima manual, Sun 29 Nov 2026 ~17:39 IST

- Lab: Programming for Problem-solving using Python 2-sec-E (Beniwal)
- Status: Live, Not started, "0 answered · 6 questions"
- Session: closes Nov 29, 11:46 PM (page line; assignment said 11:45 PM)
- Topics: Functions, OOP, File Handling, Exception Handling
- Submission: source code through a GitHub repository (per Lab 3 description)
- 6 questions, each Coding, MEDIUM, 5 marks = 30 total
- CAVEAT: this is the manual/pre-session text. Zosima re-draws variants inside a started session (Lab 4's live FPL19 differed from the manual) — verify against the live session before submitting.

## Common note on every question
Input reading and the entry-function call are handled by hidden wrapper code. Do NOT use input(), read standard input, write main(), or call the entry function yourself. Implement the specified function and any required classes/helpers and print the required output from your implementation (the wrapper does not print it). Do not print input prompts or extra messages. No comments in code (Aryan's rule).

## FPL13: Student Class with Encapsulation — display_student(name, roll, marks)
Student class: name, roll number, three marks via constructor; marks encapsulated; methods for average and result. Pass only if every mark >= 40.
Input: Line 1 name. Line 2 roll. Line 3 three integer marks.
Output (4 lines): Name: <name> / Roll: <roll> / Average: <2 decimals> / Result: <Pass or Fail>
Constraints: no leading/trailing spaces in name/roll; marks 0-100.
Ex1: Asha / CSE101 / 80 70 90 -> Name: Asha, Roll: CSE101, Average: 80.00, Result: Pass
Ex2: Ravi / R12 / 39 80 70 -> Average: 63.00, Result: Fail

## FPL14: Employee Payroll Using Inheritance and Polymorphism — display_payroll(employee_type, name, salary)
Base Employee (name, basic salary). Faculty +20% allowance, Staff +10%. Override calculate_salary().
Input: Line 1 Faculty or Staff. Line 2 name. Line 3 basic salary.
Output (3 lines): Name: <name> / Type: <Faculty or Staff> / Net Salary: <2 decimals>
Constraints: salary > 0; type exactly Faculty or Staff.
Ex1: Faculty / Asha / 50000 -> Net Salary: 60000.00
Ex2: Staff / Rohan / 30000 -> Net Salary: 33000.00

## FPL15: Comprehension, Lambda and Generator Practice — process_numbers(numbers, k)
List comprehensions: squares of every number; only even numbers. Sort original by absolute value with lambda. Generator yields first k positive multiples of 3.
Input: Line 1 n. Line 2 n integers. Line 3 k.
Output (4 lines, Python list notation): Squares: [...] / Even Numbers: [...] / Sorted by Absolute: [...] / Generated Multiples of 3: [...]
Preserve input order for squares/evens; ties in absolute value keep original relative order; keep repeats; zero is even; [] if no evens.
Constraints: 1<=n<=50; 1<=k<=20; values -100..100.
Ex1: 5 / -3 2 0 5 -1 / 4 -> Squares: [9, 4, 0, 25, 1]; Even Numbers: [2, 0]; Sorted by Absolute: [0, -1, 2, -3, 5]; Generated Multiples of 3: [3, 6, 9, 12]
Ex2: 4 / 1 4 2 8 / 3 -> Squares: [1, 16, 4, 64]; Even Numbers: [4, 2, 8]; Sorted by Absolute: [1, 2, 4, 8]; Generated Multiples of 3: [3, 6, 9]

## FPL16: Multi-Format File Persistence with Exception Handling — save_student_record(name, age_text, score_text)
Read name, age, score. Validate age int 1-120, score numeric 0-100. If invalid print Invalid Input and stop. Else save record to student.txt, student.csv, student.json, then read JSON back and print stored record. try-except for conversion/file errors.
Input: Line 1 name. Line 2 age. Line 3 score. (params are strings; convert/validate inside function)
Output (valid, 2 lines): Saved Files: student.txt student.csv student.json / Record: <name>,<age>,<score> (score 2 decimals, no spaces around commas)
Invalid/file error: print only Invalid Input. Validate all input before creating files. JSON keys name, age, score; CSV header name,age,score. Read JSON back for record output.
Constraints: name non-empty; age/score in ranges.
Ex1: Asha / 18 / 86.5 -> Saved Files: student.txt student.csv student.json; Record: Asha,18,86.50
Ex2: Rohan / 20 / 105 -> Invalid Input

## FPL17: CSV Student Marks Report — generate_marks_report(records)
Read n names+marks. Write marks.csv, read back with csv module, report class average, topper, count >= 60. Tie for topper: first from input.
Input: Line 1 n. Next n lines: name marks.
Output (3 lines): Class Average: <2 decimals> / Topper: <name> <int mark> / Above or Equal 60: <count>
marks.csv: name,marks header + one row per student. Read back with csv module before calculating. Preserve input order for ties.
Constraints: 1<=n<=100; names no spaces; marks int 0-100.
Ex1: 3 / Asha 80 / Ravi 50 / Meera 90 -> Class Average: 73.33; Topper: Meera 90; Above or Equal 60: 2
Ex2: 4 / A 10 / B 20 / C 30 / D 40 -> Class Average: 25.00; Topper: D 40; Above or Equal 60: 0

## FPL18: Inventory Manager with Custom Exception — process_inventory(initial_stock, operations)
Product class storing stock + custom InsufficientStockError. Read initial stock and q operations (ADD x / SELL x). Quantities <= 0 invalid. ADD increases stock, prints Stock. SELL decreases when sufficient, prints Sold with remaining. Sale > stock: raise/catch InsufficientStockError, print exactly "Insufficient Stock" (no trailing period). Print Final Stock after all ops.
Input: Line 1 initial stock. Line 2 q. Next q lines: ADD quantity or SELL quantity.
Output (one response per op): ADD ok: Stock: <stock> / SELL ok: Sold: <qty>, Stock: <remaining> / qty <= 0: Invalid Quantity / sale > stock: Insufficient Stock. Then Final Stock: <stock>.
Failed ops must not change stock. Check invalid quantity before stock availability. Continue after errors. Commands always ADD or SELL.
Constraints: initial stock >= 0; 1<=q<=50; quantities integers.
Ex1: 10 / 4 / SELL 3 / ADD 5 / SELL 20 / SELL 4 -> Sold: 3, Stock: 7; Stock: 12; Insufficient Stock; Sold: 4, Stock: 8; Final Stock: 8
Ex2: 5 / 3 / SELL 0 / ADD -2 / SELL 5 -> Invalid Quantity; Invalid Quantity; Sold: 5, Stock: 0; Final Stock: 0
