import io
import os
import sys
from contextlib import redirect_stdout

from fpl18 import process_inventory

BASE = os.path.dirname(os.path.abspath(__file__))

CASES = [
    ("example1", (10, [("SELL", 3), ("ADD", 5), ("SELL", 20), ("SELL", 4)]),
     "Sold: 3, Stock: 7\nStock: 12\nInsufficient Stock\nSold: 4, Stock: 8\nFinal Stock: 8\n",
     "10\n4\nSELL 3\nADD 5\nSELL 20\nSELL 4\n"),
    ("example2", (5, [("SELL", 0), ("ADD", -2), ("SELL", 5)]),
     "Invalid Quantity\nInvalid Quantity\nSold: 5, Stock: 0\nFinal Stock: 0\n",
     "5\n3\nSELL 0\nADD -2\nSELL 5\n"),
    ("edge_exact_sell", (5, [("SELL", 5), ("ADD", 10), ("SELL", 10)]),
     "Sold: 5, Stock: 0\nStock: 10\nSold: 10, Stock: 0\nFinal Stock: 0\n",
     "5\n3\nSELL 5\nADD 10\nSELL 10\n"),
]

failures = 0
for index, (label, args, expected, raw_input) in enumerate(CASES, start=1):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        process_inventory(*args)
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
