# FPL17: CSV Student Marks Report

Implements `generate_marks_report(records)`. Writes the records to `marks.csv` (header `name,marks`), reads them back with the `csv` module, and prints the class average, the topper (first student on a tie) and the number of students scoring at least 60.

## Files

- `fpl17.py` — solution (defines `generate_marks_report`)
- `test_fpl17.py` — test harness: runs each case in a temporary directory so `marks.csv` does not pollute this folder, and verifies the written CSV contents for every case
- `input1.txt`, `input2.txt`, `input3.txt` — test inputs as written in the question
- `expected_output1.txt`, `expected_output2.txt`, `expected_output3.txt` — expected outputs
- `output1.txt`, `output2.txt`, `output3.txt` — actual saved outputs from the test run

## Run the test

```
python3 test_fpl17.py
```

All 3 cases pass, including the edge case where two students tie for topper (the first from input is chosen).
