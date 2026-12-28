"""Till reconciliation tool.

Compares the cash a cashier should have (opening float + cash sales) with the
cash actually counted at close, and reports the difference and accuracy.

Usage:
    python reconcile.py                      # reads sample_shifts.csv
    python reconcile.py my_shifts.csv        # reads your own file
"""
import csv
import sys

TOLERANCE = 50.0  # Rs. difference allowed before a shift is flagged


def reconcile(row):
    expected = float(row["opening_float"]) + float(row["cash_sales"]) - float(row["cash_refunds"])
    counted = float(row["counted_cash"])
    difference = counted - expected
    accuracy = 100 * (1 - abs(difference) / expected) if expected else 100.0
    status = "OK" if abs(difference) <= TOLERANCE else "CHECK"
    return expected, counted, difference, accuracy, status


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    print(f"{'Date':<12}{'Cashier':<10}{'Expected':>10}{'Counted':>10}{'Diff':>8}{'Acc %':>8}  Status")
    print("-" * 66)
    total_acc, flagged = 0.0, 0
    for r in rows:
        exp, cnt, diff, acc, status = reconcile(r)
        total_acc += acc
        flagged += status == "CHECK"
        print(f"{r['date']:<12}{r['cashier']:<10}{exp:>10.2f}{cnt:>10.2f}{diff:>8.2f}{acc:>8.2f}  {status}")

    print("-" * 66)
    print(f"Shifts: {len(rows)} | Flagged: {flagged} | Average accuracy: {total_acc / len(rows):.2f}%")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "sample_shifts.csv")
