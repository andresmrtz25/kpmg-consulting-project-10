"""Independent verification of the synthetic dataset, using Python's standard library."""
import csv
from pathlib import Path
from decimal import Decimal
from collections import defaultdict

with (Path(__file__).parent / "Test_09_Synthetic_Data.csv").open(newline="") as file:
    rows = list(csv.DictReader(file))

# Provisional treatment, not a claim that anomalous source records are invalid.
seen = set()
adjusted = []
for row in rows:
    key = tuple(row.values())
    if key in seen or row["Post ID"] in {"P005", "P008"}:
        continue
    seen.add(key)
    adjusted.append(row)

def summarize(records):
    totals = defaultdict(lambda: [0, 0, 0])
    for row in records:
        for group in (row["Platform"], "Total"):
            for i, field in enumerate(("Impressions", "Clicks", "Engagements")):
                totals[group][i] += int(row[field])
    for group, (imp, clicks, eng) in totals.items():
        print(f"{group:10} {imp:>7,} {clicks:>7,} {eng:>7,} "
              f"CTR={Decimal(clicks)*100/imp:.4f}% ER={Decimal(eng)*100/imp:.4f}%")
    return totals["Total"]

print("Original records:", len(rows))
assert summarize(rows) == [100830, 17189, 6249]
print("Adjusted records:", len(adjusted))
assert summarize(adjusted) == [71080, 3839, 4414]
