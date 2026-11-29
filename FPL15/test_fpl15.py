import io
import os
import sys
from contextlib import redirect_stdout

from fpl15 import process_numbers

BASE = os.path.dirname(os.path.abspath(__file__))

CASES = [
    ("example1", ([-3, 2, 0, 5, -1], 4),
     "Squares: [9, 4, 0, 25, 1]\nEven Numbers: [2, 0]\nSorted by Absolute: [0, -1, 2, -3, 5]\nGenerated Multiples of 3: [3, 6, 9, 12]\n",
     "5\n-3 2 0 5 -1\n4\n"),
    ("example2", ([1, 4, 2, 8], 3),
     "Squares: [1, 16, 4, 64]\nEven Numbers: [4, 2, 8]\nSorted by Absolute: [1, 2, 4, 8]\nGenerated Multiples of 3: [3, 6, 9]\n",
     "4\n1 4 2 8\n3\n"),
    ("edge_single_no_evens", ([3], 1),
     "Squares: [9]\nEven Numbers: []\nSorted by Absolute: [3]\nGenerated Multiples of 3: [3]\n",
     "1\n3\n1\n"),
]

failures = 0
for index, (label, args, expected, raw_input) in enumerate(CASES, start=1):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        process_numbers(*args)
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
