"""Урок 11.6 — Обробка помилок та контроль виконання."""

from datetime import datetime
from airflow import DAG
from airflow.operators.empty import EmptyOperator

with DAG(
    dag_id="lesson_11_6",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
) as dag:
    # TODO 1: Налаштуй retries, retry_delay та execution_timeout.
    # TODO 2: Визнач поведінку DAG у разі помилки задачі.
    # TODO 3: Перевір логи й повідомлення про невдале виконання.
    pass
