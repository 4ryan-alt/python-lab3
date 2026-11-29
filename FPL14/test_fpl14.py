import io
import os
import sys
from contextlib import redirect_stdout

from fpl14 import display_payroll

BASE = os.path.dirname(os.path.abspath(__file__))

CASES = [
    ("example1", ("Faculty", "Asha", 50000),
     "Name: Asha\nType: Faculty\nNet Salary: 60000.00\n",
     "Faculty\nAsha\n50000\n"),
    ("example2", ("Staff", "Rohan", 30000),
     "Name: Rohan\nType: Staff\nNet Salary: 33000.00\n",
     "Staff\nRohan\n30000\n"),
    ("edge_decimal_salary", ("Faculty", "Kabir", 42500.50),
     "Name: Kabir\nType: Faculty\nNet Salary: 51000.60\n",
     "Faculty\nKabir\n42500.50\n"),
]

failures = 0
for index, (label, args, expected, raw_input) in enumerate(CASES, start=1):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        display_payroll(*args)
    actual = buffer.getvalue()
    with open(os.path.join(BASE, f"input{index}.txt"), "w") as f:
        f.write(raw_input)
    with open(os.path.join(BASE, f"expected_output{index}.txt"), "w") as f:
        f.write(expected)
    with open(os.path.join(BASE, f"output{index}.txt"), "w") as f:
        f.write(actual)
    if actual == expected:
        print(f"{label}: PASS")
    else:
        failures += 1
        print(f"{label}: FAIL")
        print(f"  expected: {expected!r}")
        print(f"  actual:   {actual!r}")
sys.exit(1 if failures else 0)
