# FPL16: Multi-Format File Persistence with Exception Handling

Implements `save_student_record(name, age_text, score_text)`. Validates age (integer 1–120) and score (numeric 0–100) with try-except. On invalid input it prints only `Invalid Input` and creates no files. On valid input it saves the same record to `student.txt`, `student.csv` (header `name,age,score`) and `student.json` (keys `name`, `age`, `score`), reads the JSON file back, and prints the saved-files line and the record.

## Files

- `fpl16.py` — solution (defines `save_student_record`)
- `test_fpl16.py` — test harness: runs each case in a temporary directory so no data files pollute this folder, verifies the created files' contents for the valid case, and verifies no files are created for invalid cases
- `input1.txt`, `input2.txt`, `input3.txt` — test inputs as written in the question
- `expected_output1.txt`, `expected_output2.txt`, `expected_output3.txt` — expected outputs
- `output1.txt`, `output2.txt`, `output3.txt` — actual saved outputs from the test run

## Run the test

```
python3 test_fpl16.py
```

All 3 cases pass. The valid case's `student.txt`, `student.csv` and `student.json` contents were verified, and the two invalid cases (score 105, age 0) created no files.
