from pathlib import Path
import ast, csv, json, hashlib

ROOT=Path(__file__).resolve().parents[1]
PROJECT=ROOT/"homework"/"orders_pipeline"

def read(rel):
 p=PROJECT/rel
 assert p.exists(),f"Не знайдено {p.relative_to(ROOT)}"
 s=p.read_text(encoding="utf-8").strip()
 assert s,f"{rel} порожній"
 return s

def test_12_1_project_contract_and_architecture():
 contract=read("docs/data_contract.md").lower()
 arch=read("docs/architecture.md").lower()
 for t in ("order_id","customer_id","amount","status","created_at"): assert t in contract
 for t in ("raw","postgresql","spark","airflow","docker","quality check"): assert t in arch
 assert (PROJECT/"docs"/"acceptance_criteria.md").exists()
 assert (PROJECT/"docs"/"architecture.svg").exists() or (PROJECT/"docs"/"architecture.png").exists()

def test_12_2_raw_files_have_hash_audit():
 report=json.loads(read("reports/extract_report.json"))
 assert report["orders"]["row_count"]==8 and report["customers"]["row_count"]==4
 for key in ("orders","customers"):
  entry=report[key]
  raw=PROJECT/"data"/"raw"/report["run_id"]/entry["source_file"]
  assert raw.exists()
  digest=hashlib.sha256(raw.read_bytes()).hexdigest()
  assert digest==entry["checksum"]

def test_12_3_transform_load_and_parquet_controls():
 report=json.loads(read("reports/transform_report.json"))
 assert report["received"]==8 and report["accepted"]==6 and report["rejected"]==2
 assert round(float(report["accepted_amount"]),2)==3990.00
 clean=PROJECT/"data"/"processed"/"accepted.csv"
 rejected=PROJECT/"data"/"rejected"/"rejected.csv"
 assert clean.exists() and rejected.exists()
 with clean.open(encoding="utf-8-sig",newline="") as f: assert len(list(csv.DictReader(f)))==6
 with rejected.open(encoding="utf-8-sig",newline="") as f:
  rows=list(csv.DictReader(f))
 assert len(rows)==2 and all(r.get("reject_reason","").strip() for r in rows)
 assert any(PROJECT.rglob("*.parquet")), "Не знайдено Spark Parquet mart"

def test_12_4_quality_tests_and_gate():
 tests=read("tests/test_quality.py")
 ast.parse(tests)
 for t in ("accepted","rejected","3990","duplicate","missing","publish"):
  assert t in tests.lower()
 report=json.loads(read("reports/quality_report.json"))
 assert report["passed"] is True and report["publish_allowed"] is True
 assert report["critical_contract_failure_blocks_load"] is True

def test_12_5_airflow_dag_and_run_report():
 dag=read("dags/orders_final_pipeline.py")
 ast.parse(dag)
 for t in ("Extract","Validate","Transform","Load","Quality","Spark","Report","catchup=False","max_active_runs=1"):
  assert t.lower() in dag.lower()
 report=json.loads(read("reports/airflow_run.json"))
 assert report["successful_tasks"]==7 and report["accepted"]==6 and report["rejected"]==2
 assert round(float(report["accepted_amount"]),2)==3990.00

def test_12_6_docker_compose_separates_metadata_and_business_databases():
 compose=read("compose.yaml").lower()
 for t in ("airflow-db","business-db","airflow-init","airflow-webserver","airflow-scheduler","localexecutor","healthcheck","service_healthy","metadata_data","business_data"):
  assert t in compose
 dockerfile=read("Dockerfile")
 assert "apache/airflow:2.10.5-python3.11" in dockerfile
 gitignore=read(".gitignore")
 assert ".env" in gitignore
 assert (PROJECT/".env.example").exists()

def test_12_7_readme_documents_reproducible_delivery():
 s=read("README.md").lower()
 for t in ("architecture","data contract","docker compose","airflow connection","pytest","troubleshooting","3990","6 unique"):
  assert t in s
 assert ".env" in read(".gitignore")
