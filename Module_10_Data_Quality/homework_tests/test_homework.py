from pathlib import Path
import csv, json, ast

ROOT=Path(__file__).resolve().parents[1]
SUB=ROOT/"homework"

def read(folder,name):
 p=SUB/folder/name
 assert p.exists(),f"Не знайдено {p.relative_to(ROOT)}"
 s=p.read_text(encoding="utf-8").strip()
 assert s,f"{name} порожній"
 return s

def csv_rows(folder,name):
 p=SUB/folder/name
 assert p.exists(),f"Не знайдено {p.relative_to(ROOT)}"
 with p.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))

def test_10_1_quality_rules_cover_dimensions():
 s=read("lesson_10_1","quality_rules.md").lower()
 for t in ("order_id","amount","customer_id","status","created_at"):
  assert t in s,f"Не описано правило {t}"
 for variants in (("completeness","повнот"),("validity","валід"),("uniqueness","унікаль"),("consistency","узгоджен"),("timeliness","своєчас")):
  assert any(v in s for v in variants),f"Не описано вимір якості {variants[0]}"

def test_10_2_validation_outputs_match_controls():
 accepted=csv_rows("lesson_10_2","accepted.csv")
 rejected=csv_rows("lesson_10_2","rejected.csv")
 assert len(accepted)==6 and len(rejected)==2
 assert all(r.get("reject_reason","").strip() for r in rejected)
 assert round(sum(float(r["amount"]) for r in accepted),2)==3990.00

def test_10_3_validator_and_tests_cover_positive_negative_cases():
 src=read("lesson_10_3","validator.py")
 test=read("lesson_10_3","test_validator.py").lower()
 ast.parse(src)
 for t in ("validate_order","total_amount"): assert t in src
 for t in ("valid","zero","status","customer_id","600"): assert t in test
 assert "assert" in test or "pytest.raises" in test

def test_10_4_etl_test_report_has_reconciliation_and_idempotency():
 d=json.loads(read("lesson_10_4","etl_test_report.json"))
 assert d["rows"]==3 and d["unique_order_ids"]==3 and float(d["amount_sum"])==600.00
 assert d["rows_after_repeat"]==3 and float(d["amount_sum_after_repeat"])==600.00
 assert d["missing_order_id_rejected"] is True

def test_10_5_logging_has_success_and_failure_records():
 d=json.loads(read("lesson_10_5","run_log.json"))
 for key in ("run_id","start_time","end_time","status","received","accepted","rejected","inserted","updated","duration_seconds"):
  assert key in d,f"Немає метрики {key}"
 assert d["status"]=="success"
 e=read("lesson_10_5","error_log.txt").lower()
 assert "error" in e and "failed" in e and "csv" in e
 assert "status=success" not in e and "status: success" not in e
