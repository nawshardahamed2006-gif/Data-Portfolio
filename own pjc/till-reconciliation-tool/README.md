# Till Reconciliation Tool (Python)

A small command-line tool that checks a cashier's end-of-shift cash. It compares the cash that should be in the till with the cash actually counted, and flags any shift that is off by more than a set amount.

Built from my retail cashier experience, where accuracy in cash handling matters every day.

> **Note:** `sample_shifts.csv` contains **made-up sample data**.

## How it works
- Expected cash = opening float + cash sales - cash refunds
- Difference = counted cash - expected cash
- Accuracy % = 100 x (1 - |difference| / expected)
- A shift is flagged `CHECK` when the difference is more than Rs. 50 (change `TOLERANCE` in the code).

## Example output
```
Date        Cashier     Expected   Counted    Diff   Acc %  Status
------------------------------------------------------------------
2026-12-01  Cashier_A   52900.00  52890.00  -10.00   99.98  OK
...
2026-12-06  Cashier_A   76400.00  76050.00 -350.00   99.54  CHECK
------------------------------------------------------------------
Shifts: 7 | Flagged: 1 | Average accuracy: 99.92%
```

## Run it
No extra libraries needed (Python 3 only).
```bash
python reconcile.py
python reconcile.py my_shifts.csv   # use your own file with the same columns
```

## Skills shown
Python, file handling (CSV), functions, business logic, clear command-line output.
