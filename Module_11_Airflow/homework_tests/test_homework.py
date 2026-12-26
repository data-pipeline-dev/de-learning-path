from pathlib import Path
import ast, json

ROOT=Path(__file__).resolve().parents[1]
SUB=ROOT/"homework"

def read(folder,name):
 p=SUB/folder/name
 assert p.exists(),f"Не знайдено {p.relative_to(ROOT)}"
 s=p.read_text(encoding="utf-8").strip()
 assert s,f"{name} порожній"
 return s

def test_11_1_workflow_has_dependencies_and_failure_behavior():
 s=read("lesson_11_1","workflow.md").lower()
 for t in ("extract","validate","transform","load","quality check","cycle","failed"):
  assert t in s

def test_11_2_airflow_architecture_components():
 s=read("lesson_11_2","airflow_architecture.md").lower()
 for t in ("webserver","scheduler","executor","worker","metadata database","logs","ui"):
  assert t in s

def test_11_3_basic_dag_has_three_ordered_tasks():
 s=read("lesson_11_3","dags/basic_pipeline.py")
 ast.parse(s)
 for t in ("extract_orders","transform_orders","report_result","PythonOperator"):
  assert t in s
 assert ">>" in s

def test_11_4_schedule_and_data_interval_documented():
 s=read("lesson_11_4","schedule.md").lower()
 for t in ("timezone","catchup=false","05:00","data interval","0 5 * * *"):
  assert t in s

def test_11_5_features_dag_uses_sensor_xcom_variable_connection():
 s=read("lesson_11_5","dags/features_pipeline.py")
 ast.parse(s)
 for t in ("FileSensor","BashOperator","xcom","Variable","postgres_training","orders.csv"):
  assert t.lower() in s.lower()
 d=json.loads(read("lesson_11_5","run_evidence.json"))
 assert d["rows"]==8 and d["variable_orders_batch_size"]==1000
 assert d["xcom_payload_keys"]==["rows","path"]

def test_11_6_retry_dag_has_expected_retry_policy_and_evidence():
 s=read("lesson_11_6","dags/retry_pipeline.py")
 ast.parse(s)
 for t in ("retries","retry_delay","execution_timeout","try_number","RuntimeError"):
  assert t in s
 assert "2" in s and ("5" in s or "seconds" in s.lower())
 d=json.loads(read("lesson_11_6","retry_evidence.json"))
 assert d["attempts"]==3 and d["final_status"]=="success"
 assert d["failed_attempts"]==2

def test_11_7_postgres_integration_dag_and_reconciliation():
 s=read("lesson_11_7","dags/orders_postgres_integration.py")
 ast.parse(s)
 for t in ("PostgresHook","postgres_training","check_source","transform","load","quality_check","ON CONFLICT"):
  assert t.lower() in s.lower()
 d=json.loads(read("lesson_11_7","reconciliation.json"))
 assert d["input_rows"]==8 and d["accepted_rows"]==6 and d["rejected_rows"]==2
 assert round(float(d["accepted_amount"]),2)==3990.00 and d["target_unique_orders"]==6

def test_11_8_docker_airflow_dag_evidence():
 s=read("lesson_11_8","dags/orders_docker_pipeline.py")
 ast.parse(s)
 for t in ("Extract","Transform","Load","Quality","postgres_training","retries","execution_timeout"):
  assert t.lower() in s.lower()
 d=json.loads(read("lesson_11_8","run_evidence.json"))
 assert d["services_healthy"] is True and d["dag_import_errors"]==0
 assert d["accepted"]==6 and d["rejected"]==2 and d["target_unique_orders"]==6
