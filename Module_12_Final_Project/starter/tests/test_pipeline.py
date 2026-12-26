import json
from pathlib import Path
import shutil
import pytest
import pipeline as p


@pytest.fixture
def project_env(tmp_path, monkeypatch):
    source = Path(__file__).resolve().parents[1]
    starter = tmp_path / "starter"
    starter.mkdir()
    shutil.copy2(source / "orders.csv", starter / "orders.csv")
    shutil.copy2(source / "customers.csv", starter / "customers.csv")
    data = tmp_path / "data"
    monkeypatch.setattr(p, "STARTER", starter)
    monkeypatch.setattr(p, "DATA_ROOT", data)
    return starter, data


def test_01_extract_is_immutable_and_audited(project_env):
    starter, data = project_env
    result = p.extract("pytest-run-001")
    assert result["received"] == 8
    assert result["customers"] == 4
    raw = Path(result["raw_dir"])
    for name in ("orders.csv", "customers.csv"):
        assert (raw / name).read_bytes() == (starter / name).read_bytes()
    report = json.loads(Path(result["extract_report_path"]).read_text(encoding="utf-8"))
    assert report["run_id"] == "pytest-run-001"
    assert {item["file"] for item in report["files"]} == {"orders.csv", "customers.csv"}
    assert all(item["sha256"] and item["status"] == "success" for item in report["files"])


def test_02_validation_accepts_six_rejects_two_and_reconciles(project_env):
    p.extract("pytest-run-002")
    extracted = p.extract("pytest-run-002")
    result = p.validate(extracted)
    assert result["received"] == 8
    assert result["accepted"] == 6
    assert result["rejected"] == 2
    assert result["accepted_amount"] == pytest.approx(3990.00)
    accepted = __import__("pandas").read_csv(result["accepted_path"])
    rejected = __import__("pandas").read_csv(result["rejected_path"])
    assert len(accepted) == 6
    assert len(rejected) == 2
    assert rejected["reject_reason"].notna().all()
    assert rejected["reject_reason"].str.len().gt(0).all()


def test_03_transform_enriches_every_accepted_order(project_env):
    extracted = p.extract("pytest-run-003")
    validated = p.validate(extracted)
    result = p.transform(validated)
    import pandas as pd
    frame = pd.read_csv(result["processed_path"])
    assert result["transformed_rows"] == 6
    assert len(frame) == 6
    assert {"customer_name", "city"} <= set(frame.columns)
    assert frame["customer_name"].notna().all()
    assert frame["city"].notna().all()


def test_04_load_implementation_contains_upsert_and_audit_contract():
    source = Path(p.__file__).read_text(encoding="utf-8").lower()
    assert "on conflict" in source, "Load має бути ідемпотентним через UPSERT."
    assert "pipeline_audit" in source, "Збережи аудит запуску в pipeline_audit."
    assert "inserted" in source and "updated" in source


def test_05_quality_check_enforces_reconciliation_and_amount():
    source = Path(p.__file__).read_text(encoding="utf-8").lower()
    assert "received" in source and "accepted" in source and "rejected" in source
    assert "unique_orders" in source or "count(distinct order_id)" in source
    assert "total_amount" in source or "sum(amount)" in source


def test_06_spark_mart_writes_readable_parquet(project_env):
    pytest.importorskip("pyspark")
    extracted = p.extract("pytest-run-006")
    validated = p.validate(extracted)
    transformed = p.transform(validated)
    result = p.spark_mart(transformed)
    path = result["parquet_path"]
    from pyspark.sql import SparkSession
    spark = SparkSession.builder.master("local[2]").appName("capstone-test-read").getOrCreate()
    try:
        mart = spark.read.parquet(path)
        assert {"order_month", "city", "status", "order_count", "total_amount"} <= set(mart.columns)
        assert mart.count() > 0
        assert mart.agg({"order_count": "sum"}).first()[0] == 6
    finally:
        spark.stop()


def test_07_report_is_machine_readable_and_omits_internal_file_paths(project_env):
    extracted = p.extract("pytest-run-007")
    validated = p.validate(extracted)
    transformed = p.transform(validated)
    result = p.write_report(transformed)
    report_path = Path(result["report_path"])
    assert report_path.exists()
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["received"] == 8
    assert report["accepted"] == 6
    assert report["rejected"] == 2
    assert "raw_dir" not in report
    assert "accepted_path" not in report
    assert "processed_path" not in report
