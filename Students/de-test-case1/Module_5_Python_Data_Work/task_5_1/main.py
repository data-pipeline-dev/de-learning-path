import csv
import json


with open("pipeline_config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

source_file = config["source_file"]
target_file = config["target_file"]
required_status = config["required_status"]

with open(source_file, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    fieldnames = reader.fieldnames
    paid_orders = [
        row for row in reader
        if row["status"] == required_status
    ]


with open(target_file, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(paid_orders)

total_amount = sum(float(row["amount"]) for row in paid_orders)
print(f"Processed orders: {len(paid_orders)}")
print(f"Total amount: {total_amount:.2f}")
