import csv
import io
import json
import os
import sys
import tempfile
from contextlib import redirect_stdout

from fpl16 import save_student_record

BASE = os.path.dirname(os.path.abspath(__file__))

CASES = [
    ("example1", ("Asha", "18", "86.5"),
     "Saved Files: student.txt student.csv student.json\nRecord: Asha,18,86.50\n",
     "Asha\n18\n86.5\n"),
    ("example2", ("Rohan", "20", "105"),
     "Invalid Input\n",
     "Rohan\n20\n105\n"),
    ("edge_age_zero", ("Kabir", "0", "70"),
     "Invalid Input\n",
     "Kabir\n0\n70\n"),
]

failures = 0
for index, (label, args, expected, raw_input) in enumerate(CASES, start=1):
    with open(os.path.join(BASE, f"input{index}.txt"), "w") as f:
        f.write(raw_input)
    with open(os.path.join(BASE, f"expected_output{index}.txt"), "w") as f:
        f.write(expected)
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            save_student_record(*args)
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
        if label == "example1":
            with open("student.txt") as f:
                txt = f.read()
            with open("student.json") as f:
                data = json.load(f)
            with open("student.csv", newline="") as f:
                rows = list(csv.reader(f))
            ok = (
                txt == "Asha,18,86.50"
                and data == {"name": "Asha", "age": 18, "score": 86.5}
                and rows == [["name", "age", "score"], ["Asha", "18", "86.50"]]
            )
            if ok:
                print(f"{label}: PASS (files verified)")
            else:
                failures += 1
                print(f"{label}: FAIL (file contents wrong: txt={txt!r} json={data!r} csv={rows!r})")
        else:
            leftovers = [n for n in ("student.txt", "student.csv", "student.json") if os.path.exists(n)]
            if leftovers:
                failures += 1
                print(f"{label}: FAIL (files created on invalid input: {leftovers})")
            else:
                print(f"{label}: PASS (no files created)")
        os.chdir(BASE)
sys.exit(1 if failures else 0)
