"""Урок 11.5 — Основні можливості Airflow."""

from datetime import datetime
from airflow import DAG
from airflow.operators.empty import EmptyOperator

with DAG(
    dag_id="lesson_11_5",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
) as dag:
    # TODO 1: Обери оператори та сенсори, потрібні для сценарію.
    # TODO 2: Налаштуй Connections або Variables без запису секретів у код.
    # TODO 3: Передай потрібні дані між задачами через XCom.
    pass
