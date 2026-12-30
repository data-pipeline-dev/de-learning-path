"""
Домашнє завдання 5.1 — Робота з файлами та директоріями

Заповни TODO-блоки. Не змінюй назви файлів і структуру папок,
оскільки автоматична перевірка очікує саме їх.
"""

import csv
import json
from pathlib import Path


# Усі шляхи будуються відносно розташування цього файлу main.py.
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "data" / "input"
OUTPUT_DIR = BASE_DIR / "data" / "output"
CONFIG_FILE = INPUT_DIR / "pipeline_config.json"


def load_config(config_path):
    """Прочитай JSON-конфігурацію та поверни словник з параметрами."""
    # TODO 1:
    # Відкрий config_path у режимі читання з encoding="utf-8".
    # Прочитай дані за допомогою json.load() і поверни результат.
    pass


def read_and_filter_orders(source_path, required_status):
    """Прочитай CSV, залиш потрібний статус і порахуй суму amount."""
    filtered_rows = []
    total_amount = 0.0

    # TODO 2:
    # 1. Відкрий source_path з encoding="utf-8" та newline="".
    # 2. Створи csv.DictReader.
    # 3. Для кожного рядка перевір поле "status".
    # 4. Якщо статус дорівнює required_status:
    #    - додай рядок до filtered_rows;
    #    - додай float(row["amount"]) до total_amount.
    #
    # Поверни filtered_rows і total_amount.
    pass


def write_orders(rows, target_path):
    """Запиши відібрані рядки у вихідний CSV."""
    # TODO 3:
    # 1. Створи батьківську директорію target_path, якщо її ще немає.
    # 2. Відкрий target_path у режимі запису з encoding="utf-8"
    #    та newline="".
    # 3. Створи csv.DictWriter з полями:
    #    ["order_id", "customer_id", "amount", "status"]
    # 4. Запиши заголовок і всі рядки.
    pass


def main():
    # Перевір, що конфігурація існує.
    if not CONFIG_FILE.is_file():
        print(f"Configuration file is missing: {CONFIG_FILE}")
        return

    config = load_config(CONFIG_FILE)

    # Назви вхідного та вихідного файлів беремо з JSON,
    # а не прописуємо безпосередньо в коді.
    source_path = INPUT_DIR / config["source_file"]
    target_path = OUTPUT_DIR / config["target_file"]
    required_status = config["required_status"]

    if not source_path.is_file():
        print(f"Source file is missing: {source_path}")
        return

    rows, total_amount = read_and_filter_orders(
        source_path,
        required_status,
    )
    write_orders(rows, target_path)

    print(f"Rows written: {len(rows)}")
    print(f"Total amount: {total_amount:.2f}")


if __name__ == "__main__":
    main()
