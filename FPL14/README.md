# FPL14: Employee Payroll Using Inheritance and Polymorphism

Implements `display_payroll(employee_type, name, salary)`. A base `Employee` class is extended by `Faculty` (20% allowance on basic salary) and `Staff` (10% allowance), each overriding `calculate_salary()`.

## Files

- `fpl14.py` — solution (defines `Employee`, `Faculty`, `Staff` and `display_payroll`)
- `test_fpl14.py` — test harness: calls `display_payroll` with the two question examples plus an edge case (decimal salary) and compares printed output character-for-character
- `input1.txt`, `input2.txt`, `input3.txt` — test inputs as written in the question
- `expected_output1.txt`, `expected_output2.txt`, `expected_output3.txt` — expected outputs
- `output1.txt`, `output2.txt`, `output3.txt` — actual saved outputs from the test run

## Run the test

```
python3 test_fpl14.py
```

All 3 cases pass.
