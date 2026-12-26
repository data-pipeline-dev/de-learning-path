from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parents[1]
SUBMISSIONS = ROOT / "homework"

def text_file(folder, name):
    p = SUBMISSIONS / folder / name
    assert p.exists(), f"Не знайдено {p.relative_to(ROOT)}"
    value = p.read_text(encoding="utf-8").strip()
    assert value, f"{name} порожній"
    return value

def csv_rows(folder, name):
    p = SUBMISSIONS / folder / name
    assert p.exists(), f"Не знайдено {p.relative_to(ROOT)}"
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def test_7_1_pipeline_design_and_failure_paths():
    s = text_file("lesson_7_1", "pipeline_design.md").lower()
    for stage in ("source", "extract", "raw", "transform", "load", "postgresql", "monitoring"):
        assert stage in s, f"Не описано етап {stage}"
    for failure in ("csv", "api", "postgresql"):
        assert failure in s, f"Не описано обробку помилки {failure}"
    assert "batch" in s and "streaming" in s

def test_7_2_etl_elt_architectures_distinguish_scenarios():
    s = text_file("lesson_7_2", "etl_elt_architecture.md").lower()
    for term in ("scenario a", "scenario b", "etl", "elt", "raw", "staging", "curated", "transform", "load"):
        assert term in s, f"Архітектура має містити {term}"
    assert s.count("risk") >= 2 or s.count("ризик") >= 2

def test_7_3_extract_report_has_exact_source_counts():
    rows = csv_rows("lesson_7_3", "extract_report.csv")
    assert {"source_name", "received_rows", "status"} <= set(rows[0])
    counts = {r["source_name"].lower(): int(r["received_rows"]) for r in rows}
    assert counts.get("orders.csv") == 5
    assert counts.get("api") == 3
    s = text_file("lesson_7_3", "answer.md").lower()
    assert "503" in s and "retry" in s

def test_7_4_transform_outputs_match_business_control_totals():
    clean = csv_rows("lesson_7_4", "clean_orders.csv")
    rejected = csv_rows("lesson_7_4", "rejected_orders.csv")
    summary = csv_rows("lesson_7_4", "sales_summary.csv")
    assert len(clean) == 6
    assert len(rejected) == 2
    assert all("reject_reason" in r and r["reject_reason"].strip() for r in rejected)
    total = round(sum(float(r["amount"]) for r in clean), 2)
    assert total == 3990.00
    assert summary and {"city", "status", "order_count", "total_amount"} <= set(summary[0])

def test_7_5_upsert_sql_is_idempotent_and_uses_conflict_key():
    s = text_file("lesson_7_5", "upsert.sql").lower()
    for term in ("insert into", "on conflict", "order_id", "do update", "excluded"):
        assert term in s, f"upsert.sql має містити {term}"
    assert "902" in s and "904" in s and "909" in s

def test_7_6_reliability_report_proves_idempotency_and_watermark():
    p = SUBMISSIONS / "lesson_7_6" / "run_report.json"
    assert p.exists(), "Створи run_report.json з результатами запусків"
    report = json.loads(p.read_text(encoding="utf-8"))
    assert report["after_runs_1_3"]["unique_events"] == 5
    assert report["after_run_4a_rollback"]["unique_events"] == 5
    assert report["after_run_4a_rollback"]["watermark_unchanged"] is True
    assert report["after_run_4b_commit"]["unique_events"] == 7
    assert report["after_run_4b_commit"]["inserted"] == 2

def test_7_7_local_etl_project_reconciles_expected_totals():
    project = SUBMISSIONS / "lesson_7_7" / "orders_etl"
    for rel in ("README.md", "requirements.txt", ".gitignore", "src/extract.py", "src/transform.py", "src/load.py", "src/main.py", "sql/create_target.sql"):
        assert (project / rel).exists(), f"У проєкті відсутній {rel}"
    report = project / "reports" / "reconciliation.json"
    assert report.exists(), "Створи reports/reconciliation.json"
    data = json.loads(report.read_text(encoding="utf-8"))
    assert data["input_rows"] == 8
    assert data["accepted_rows"] == 6
    assert data["rejected_rows"] == 2
    assert round(float(data["accepted_amount"]), 2) == 3990.00
    assert data["target_unique_orders"] == 6
    assert data["second_run_inserted"] == 0
    assert data["second_run_updated"] == 6
