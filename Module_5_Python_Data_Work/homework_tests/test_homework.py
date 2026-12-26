import csv
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
STARTER = ROOT / "homework_starter"
HOMEWORK = ROOT / "homework"


def run_lesson(folder_name, input_files=()):
    project = HOMEWORK / folder_name
    assert (project / "main.py").exists(), (
        f"Створи {folder_name}/main.py та реалізуй домашнє завдання."
    )
    for relative in input_files:
        source = STARTER / folder_name / relative
        target = project / relative
        assert source.exists(), f"Не знайдено наданий starter-файл: {source}"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    result = subprocess.run(
        [sys.executable, "main.py"],
        cwd=project,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stderr or result.stdout
    return project, result


def read_csv(path):
    assert path.exists(), f"Не створено очікуваний файл: {path.name}"
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def test_5_1_file_processing_and_config():
    project, result = run_lesson(
        "lesson_5_1",
        ["data/input/orders.csv", "data/input/pipeline_config.json"],
    )
    rows = read_csv(project / "data/output/paid_orders.csv")
    assert len(rows) == 5
    assert {row["status"] for row in rows} == {"paid"}
    assert sum(float(row["amount"]) for row in rows) == pytest.approx(3880.00)
    assert "Rows written: 5" in result.stdout
    assert "3880.00" in result.stdout


def test_5_2_datetime_processing_and_rejects():
    project, result = run_lesson("lesson_5_2", ["payment_events.csv"])
    accepted = read_csv(project / "processed_orders.csv")
    rejected = read_csv(project / "rejected_orders.csv")
    assert len(accepted) == 5
    assert len(rejected) == 1
    assert rejected[0]["order_id"] == "206"
    assert all("payment_minutes" in row and "created_date" in row for row in accepted)
    assert "Accepted: 5" in result.stdout
    assert "Rejected: 1" in result.stdout
    assert "42.0" in result.stdout


def test_5_3_regex_validation_outputs_valid_and_rejected():
    project, result = run_lesson("lesson_5_3", ["contact_validation.csv"])
    valid = read_csv(project / "valid_values.csv")
    rejected = read_csv(project / "rejected_values.csv")
    assert len(valid) == 15
    assert len(rejected) == 5
    assert sum(row["value_type"] == "order_code" for row in valid) == 8
    assert sum(row["value_type"] == "email" for row in valid) == 7
    assert all(row["reject_reason"] for row in rejected)
    assert "Valid order codes: 8" in result.stdout
    assert "Valid emails: 7" in result.stdout


def test_5_4_api_pagination_deduplication_and_error_handling():
    project, result = run_lesson("lesson_5_4")
    output = project / "api_orders.json"
    assert output.exists()
    orders = json.loads(output.read_text(encoding="utf-8"))
    ids = [row["order_id"] for row in orders]
    assert ids == [501, 502, 503, 504, 505]
    assert len(ids) == len(set(ids))
    assert sum(row["amount"] for row in orders) == 4250
    assert "503" in result.stdout or "HTTP 503" in result.stdout
    assert "Unique orders: 5" in result.stdout


def test_5_5_pandas_join_and_city_aggregation():
    project, result = run_lesson("lesson_5_5", ["orders.csv", "customers.csv"])
    rows = read_csv(project / "sales_by_city.csv")
    actual = {
        row["city"]: (int(row["order_count"]), float(row["total_amount"]))
        for row in rows
    }
    assert actual == {
        "Dnipro": (1, 640.0),
        "Kyiv": (3, 1770.0),
        "Lviv": (2, 1150.0),
        "Odesa": (2, 1700.0),
    }
    assert "Paid orders: 8" in result.stdout
    assert "Paid amount: 5260" in result.stdout


def test_5_6_data_quality_accept_reject_and_reconciliation():
    project, result = run_lesson("lesson_5_6", ["orders_quality.csv"])
    valid = read_csv(project / "valid_orders.csv")
    rejected = read_csv(project / "rejected_orders.csv")
    assert len(valid) == 9
    assert len(rejected) == 6
    assert all(row["reject_reason"] for row in rejected)
    assert sum(float(row["amount_num"]) for row in valid) == pytest.approx(6140.0)
    assert "Valid: 9" in result.stdout
    assert "Rejected: 6" in result.stdout
    assert "Reconciliation: 15" in result.stdout


def test_5_7_logging_and_missing_source_error():
    project, _ = run_lesson("lesson_5_7", ["orders_logging.csv"])
    valid = read_csv(project / "valid_orders.csv")
    log_path = project / "logs/pipeline.log"
    assert len(valid) == 8
    assert sum(float(row["amount"]) for row in valid) == pytest.approx(3570.0)
    assert log_path.exists()
    log_text = log_path.read_text(encoding="utf-8")
    assert "INFO" in log_text and "WARNING" in log_text
    assert "Order 505" in log_text and "Order 507" in log_text

    source = project / "orders_logging.csv"
    backup = project / "orders_logging.csv.bak"
    source.rename(backup)
    try:
        missing = subprocess.run(
            [sys.executable, "main.py"],
            cwd=project,
            capture_output=True,
            text=True,
            timeout=60,
        )
    finally:
        backup.rename(source)
    assert missing.returncode == 0
    error_log = log_path.read_text(encoding="utf-8")
    assert "ERROR" in error_log and "Source file is missing" in error_log
    assert "Traceback" not in error_log
