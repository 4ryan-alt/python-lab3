import io
import os
import sys
from contextlib import redirect_stdout

from fpl13 import display_student

BASE = os.path.dirname(os.path.abspath(__file__))

CASES = [
    ("example1", ("Asha", "CSE101", [80, 70, 90]),
     "Name: Asha\nRoll: CSE101\nAverage: 80.00\nResult: Pass\n",
     "Asha\nCSE101\n80 70 90\n"),
    ("example2", ("Ravi", "R12", [39, 80, 70]),
     "Name: Ravi\nRoll: R12\nAverage: 63.00\nResult: Fail\n",
     "Ravi\nR12\n39 80 70\n"),
    ("edge_all_40", ("Meera", "M7", [40, 40, 40]),
     "Name: Meera\nRoll: M7\nAverage: 40.00\nResult: Pass\n",
     "Meera\nM7\n40 40 40\n"),
]

failures = 0
for index, (label, args, expected, raw_input) in enumerate(CASES, start=1):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        display_student(*args)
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
