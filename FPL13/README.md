# FPL13: Student Class with Encapsulation

Implements `display_student(name, roll, marks)`. A `Student` class stores name, roll number and three marks (marks kept private), with methods to calculate the average and the result. A student passes only if every mark is at least 40.

## Files

- `fpl13.py` — solution (defines `Student` and `display_student`)
- `test_fpl13.py` — test harness: calls `display_student` with the two question examples plus an edge case (all marks exactly 40) and compares printed output character-for-character
- `input1.txt`, `input2.txt`, `input3.txt` — test inputs as written in the question
- `expected_output1.txt`, `expected_output2.txt`, `expected_output3.txt` — expected outputs
- `output1.txt`, `output2.txt`, `output3.txt` — actual saved outputs from the test run

## Run the test

```
python3 test_fpl13.py
```

All 3 cases pass.
