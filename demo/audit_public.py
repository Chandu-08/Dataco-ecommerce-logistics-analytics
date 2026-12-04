"""Fail if tracked public CSVs contain direct identifiers or raw record exports."""
import csv
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
blocked_names = {"datacosupplychaindataset.csv", "descriptiondatacosupplychain.csv", "tokenized_access_logs.csv", "fact_order_items.csv", "fact_orders.csv", "customer_rfm.csv"}
blocked_fields = {"customer id", "order customer id", "customer name", "customer email", "customer password", "customer street", "customer firstname", "customer lastname", "ip", "url", "order id", "order item id", "customer_id", "order_id", "order_item_id"}
checked = 0
for rel in filter(None, paths):
    path = Path(rel)
    if path.name.lower() in blocked_names:
        raise SystemExit(f"Blocked tracked source or row-level file: {rel}")
    if path.suffix.lower() != ".csv" or path.parts[0] != "data":
        continue
    with (ROOT / path).open(newline="", encoding="utf-8-sig") as f:
        header = next(csv.reader(f))
    exposed = blocked_fields.intersection(x.strip().lower() for x in header)
    if exposed:
        raise SystemExit(f"Blocked identifiers in {rel}: {sorted(exposed)}")
    checked += 1
print(f"PASS: checked {checked} tracked aggregate CSV headers; raw and row-level exports are absent")
