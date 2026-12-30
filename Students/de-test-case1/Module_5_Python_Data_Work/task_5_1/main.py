
import csv
import json
from pathlib import Path


def main():
    input_dir = Path("data/input")
    output_dir = Path("data/output")

    # 1. Читаємо конфігурацію
    config_path = input_dir / "pipeline_config.json"

    
    with open(config_path, "r", encoding="utf-8") as file:
        config = json.load(file)

    source_file = config["source_file"]
    target_file = config["target_file"]
    required_status = config["required_status"]

    # 2. Формуємо шляхи до файлів
    source_path = input_dir / source_file
    target_path = output_dir / target_file

    # 3. Створюємо папку для результату
    output_dir.mkdir(parents=True, exist_ok=True)

    # 4. Читаємо CSV та відбираємо потрібні записи
    paid_orders = []
    total_amount = 0.0

    with open(source_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["status"] == required_status:
                paid_orders.append(row)
                total_amount += float(row["amount"])

    # 5. Записуємо результат в інший CSV
    fieldnames = ["order_id", "customer_id", "amount", "status"]

    with open(target_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(paid_orders)

    # 6. Виводимо результати
    print(f"Rows written: {len(paid_orders)}")
    print(f"Total amount: {total_amount:.2f}")



if __name__ == "__main__":
    main()
