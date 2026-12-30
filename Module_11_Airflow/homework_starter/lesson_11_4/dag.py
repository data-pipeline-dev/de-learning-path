"""Урок 11.4 — Налаштування виконання процесів."""

from datetime import datetime
from airflow import DAG
from airflow.operators.empty import EmptyOperator

with DAG(
    dag_id="lesson_11_4",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
) as dag:
    # TODO 1: Вкажи start_date, schedule та catchup відповідно до умови.
    # TODO 2: Перевір планові інтервали запуску.
    # TODO 3: Порівняй manual run та scheduled run.
    pass
