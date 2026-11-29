# FPL15: Comprehension, Lambda and Generator Practice

Implements `process_numbers(numbers, k)`. Uses list comprehensions for squares and even numbers, sorts by absolute value with a lambda, and uses a generator for the first k positive multiples of 3.

## Files

- `fpl15.py` — solution (defines a `multiples_of_three` generator and `process_numbers`)
- `test_fpl15.py` — test harness: calls `process_numbers` with the two question examples plus an edge case (single number, no even numbers, k = 1) and compares printed output character-for-character
- `input1.txt`, `input2.txt`, `input3.txt` — test inputs as written in the question
- `expected_output1.txt`, `expected_output2.txt`, `expected_output3.txt` — expected outputs
- `output1.txt`, `output2.txt`, `output3.txt` — actual saved outputs from the test run

## Run the test

```
python3 test_fpl15.py
```

All 3 cases pass.
