import csv
import tracemalloc
from decimal import Decimal, InvalidOperation


def read_sales(file_path):
    with open(file_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            yield row


tracemalloc.start()

totals = {}
total_rows = 0
normalized_rows = 0
invalid_rows = 0

for row in read_sales("sales_2026201210.csv"):
    total_rows += 1
    raw_amount = row["amount"]

    try:
        amount = Decimal(raw_amount)
    except InvalidOperation:
        if "," in raw_amount and "." not in raw_amount:
            amount = Decimal(raw_amount.replace(",", "."))
            normalized_rows += 1
        else:
            invalid_rows += 1
            continue

    key = (row["category"], row["store"])
    totals[key] = totals.get(key, Decimal("0")) + amount

current_memory, peak_memory = tracemalloc.get_traced_memory()
tracemalloc.stop()

print("Total rows:", total_rows)
print("Normalized amount rows:", normalized_rows)
print("Invalid rows:", invalid_rows)
print("Category and store totals:")

for key, total in sorted(totals.items()):
    print(key, total)

print("Peak memory:", peak_memory, "bytes")