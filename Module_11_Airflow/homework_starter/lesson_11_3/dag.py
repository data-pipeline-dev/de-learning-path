"""Урок 11.3 — Основи DAG."""

from datetime import datetime
from airflow import DAG
from airflow.operators.empty import EmptyOperator

with DAG(
    dag_id="lesson_11_3",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
) as dag:
    # TODO 1: Створи DAG із параметрами з умови.
    # TODO 2: Додай задачі та залежності між ними.
    # TODO 3: Перевір DAG у локальному Airflow.
    pass
