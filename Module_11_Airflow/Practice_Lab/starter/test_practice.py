from pathlib import Path
import os
import shutil
import pytest

p = pytest.importorskip("airflow")
from airflow.models import DagBag
from airflow.sensors.filesystem import FileSensor
from airflow.utils.trigger_rule import TriggerRule
import practice as helpers

ROOT = Path(__file__).resolve().parent
DAGS_DIR = ROOT / "dags"
COMPOSE_FILE = ROOT / "compose.yaml"


@pytest.fixture(scope="module")
def dag():
    assert DAGS_DIR.exists(), "Створи starter/dags/orders_pipeline.py."
    bag = DagBag(dag_folder=str(DAGS_DIR), include_examples=False)
    assert not bag.import_errors, f"Помилки імпорту DAG: {bag.import_errors}"
    result = bag.get_dag("orders_pipeline")
    assert result is not None, "Не знайдено DAG з dag_id='orders_pipeline'."
    return result


def test_01_dag_has_extract_transform_load_and_no_cycles(dag):
    assert {"extract", "transform", "load"} <= set(dag.task_ids)
    assert dag.get_task("transform") in dag.get_task("extract").downstream_list
    assert dag.get_task("load") in dag.get_task("transform").downstream_list
    dag.topological_sort()


def test_02_validation_tasks_can_run_in_parallel_before_publish(dag):
    assert {"validate_customers", "validate_products", "publish"} <= set(dag.task_ids)
    publish = dag.get_task("publish")
    upstream = {task.task_id for task in publish.upstream_list}
    assert {"validate_customers", "validate_products"} <= upstream


def test_03_metadata_database_cli_check_is_available():
    cli = shutil.which("airflow")
    if not cli:
        pytest.skip("Airflow CLI недоступний у цьому Python-середовищі.")
    result = __import__("subprocess").run([cli, "db", "check"], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr or result.stdout


def test_04_xcom_contains_only_small_metadata():
    payload = helpers.xcom_metadata(125, "shared/orders/run-001.csv")
    assert payload == {"row_count": 125, "output_path": "shared/orders/run-001.csv"}
    assert not any(hasattr(value, "columns") for value in payload.values())


def test_05_data_interval_uses_scheduler_context():
    start, end = helpers.get_data_interval({
        "data_interval_start": "2026-01-01T00:00:00",
        "data_interval_end": "2026-02-01T00:00:00",
    })
    assert str(start).startswith("2026-01-01")
    assert str(end).startswith("2026-02-01")


def test_06_catchup_is_disabled(dag):
    assert helpers.catchup_disabled(dag) is True


def test_07_transient_failures_have_bounded_retries(dag):
    for task_id in ("extract", "load"):
        task = dag.get_task(task_id)
        assert task.retries == 2


def test_08_postgres_connection_uses_connection_id_not_inline_password(dag):
    source_files = list(DAGS_DIR.glob("*.py"))
    source = "\n".join(file.read_text(encoding="utf-8") for file in source_files)
    assert "postgres_default" in source
    assert "password=" not in source.lower()
    assert "postgresql://" not in source.lower()


def test_09_load_is_idempotent_by_unique_key(dag):
    load_task = dag.get_task("load")
    source = getattr(getattr(load_task, "python_callable", None), "__code__", None)
    if source is None:
        pytest.skip("Перевірка SQL idempotency виконується окремим PostgreSQL integration test.")
    code = source.co_consts
    text = " ".join(str(item) for item in code)
    assert "ON CONFLICT" in text.upper() or "UPSERT" in text.upper()


def test_10_sensor_waits_for_file_with_timeout(dag):
    sensors = [task for task in dag.tasks if isinstance(task, FileSensor)]
    assert sensors, "Додай FileSensor для очікування вхідного файлу."
    assert all(task.timeout > 0 and task.poke_interval > 0 for task in sensors)


def test_11_publish_is_blocked_by_quality_check(dag):
    assert {"quality_check", "publish"} <= set(dag.task_ids)
    publish = dag.get_task("publish")
    assert "quality_check" in {task.task_id for task in publish.upstream_list}
    assert publish.trigger_rule == TriggerRule.ALL_SUCCESS


def test_12_workers_share_intermediate_data_volume():
    assert COMPOSE_FILE.exists(), "Створи starter/compose.yaml з shared volume."
    import yaml
    compose = yaml.safe_load(COMPOSE_FILE.read_text(encoding="utf-8"))
    volumes = compose.get("volumes", {})
    assert any("shared" in name for name in volumes)
    services = compose.get("services", {})
    mounted = []
    for service_name, service in services.items():
        for mount in service.get("volumes", []):
            if "shared" in str(mount):
                mounted.append(service_name)
    assert len(set(mounted)) >= 2
