"""Урок 11.1 — Основи оркестрації."""

from datetime import datetime
from airflow import DAG
from airflow.operators.empty import EmptyOperator

with DAG(
    dag_id="lesson_11_1",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
) as dag:
    # TODO 1: Визнач задачі процесу та залежності між ними.
    # TODO 2: Створи DAG із послідовністю задач за умовою.
    # TODO 3: Перевір порядок виконання та кінцевий стан.
    pass
