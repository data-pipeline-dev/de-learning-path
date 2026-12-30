"""Навчальний DAG для локального Airflow."""

from datetime import datetime
from airflow import DAG
from airflow.operators.empty import EmptyOperator

with DAG(dag_id="starter_etl", start_date=datetime(2026, 1, 1), schedule=None, catchup=False) as dag:
    # TODO: Додай Extract, Transform, Load та перевірку якості.
    pass
