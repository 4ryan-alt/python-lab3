# FPL18: Inventory Manager with Custom Exception

Implements `process_inventory(initial_stock, operations)`. A `Product` class stores the stock and a custom `InsufficientStockError` is raised when a sale exceeds available stock. Quantities of zero or less print `Invalid Quantity` (checked before stock availability), a sale above stock prints exactly `Insufficient Stock` (no trailing period), and `Final Stock` is printed after all operations. Failed operations never change the stock.

## Files

- `fpl18.py` — solution (defines `InsufficientStockError`, `Product` and `process_inventory`)
- `test_fpl18.py` — test harness: calls `process_inventory` with the two question examples plus an edge case (selling exactly the available stock) and compares printed output character-for-character
- `input1.txt`, `input2.txt`, `input3.txt` — test inputs as written in the question
- `expected_output1.txt`, `expected_output2.txt`, `expected_output3.txt` — expected outputs
- `output1.txt`, `output2.txt`, `output3.txt` — actual saved outputs from the test run

## Run the test

```
python3 test_fpl18.py
```

All 3 cases pass.
