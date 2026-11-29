import csv
import io
import os
import sys
import tempfile
from contextlib import redirect_stdout

from fpl17 import generate_marks_report

BASE = os.path.dirname(os.path.abspath(__file__))

CASES = [
    ("example1", [("Asha", 80), ("Ravi", 50), ("Meera", 90)],
     "Class Average: 73.33\nTopper: Meera 90\nAbove or Equal 60: 2\n",
     "3\nAsha 80\nRavi 50\nMeera 90\n",
     [["name", "marks"], ["Asha", "80"], ["Ravi", "50"], ["Meera", "90"]]),
    ("example2", [("A", 10), ("B", 20), ("C", 30), ("D", 40)],
     "Class Average: 25.00\nTopper: D 40\nAbove or Equal 60: 0\n",
     "4\nA 10\nB 20\nC 30\nD 40\n",
     [["name", "marks"], ["A", "10"], ["B", "20"], ["C", "30"], ["D", "40"]]),
    ("edge_topper_tie", [("Asha", 90), ("Ravi", 90), ("Meera", 70)],
     "Class Average: 83.33\nTopper: Asha 90\nAbove or Equal 60: 3\n",
     "3\nAsha 90\nRavi 90\nMeera 70\n",
     [["name", "marks"], ["Asha", "90"], ["Ravi", "90"], ["Meera", "70"]]),
]

failures = 0
for index, (label, records, expected, raw_input, expected_rows) in enumerate(CASES, start=1):
    with open(os.path.join(BASE, f"input{index}.txt"), "w") as f:
        f.write(raw_input)
    with open(os.path.join(BASE, f"expected_output{index}.txt"), "w") as f:
        f.write(expected)
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            generate_marks_report(records)
        actual = buffer.getvalue()
        with open(os.path.join(BASE, f"output{index}.txt"), "w") as f:
            f.write(actual)
        if actual != expected:
            failures += 1
            print(f"{label}: FAIL")
            print(f"  expected: {expected!r}")
            print(f"  actual:   {actual!r}")
            os.chdir(BASE)
            continue
        with open("marks.csv", newline="") as f:
            rows = list(csv.reader(f))
        if rows == expected_rows:
            print(f"{label}: PASS (marks.csv verified)")
        else:
            failures += 1
            print(f"{label}: FAIL (marks.csv wrong: {rows!r})")
        os.chdir(BASE)
sys.exit(1 if failures else 0)
