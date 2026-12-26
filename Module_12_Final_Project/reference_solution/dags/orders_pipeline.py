from datetime import timedelta

import pendulum
from airflow import DAG
from airflow.operators.python import PythonOperator

from src.pipeline import extract, validate, transform, load, quality_check, spark_mart, write_report


def run_extract(**context):
    return extract(context["run_id"])


def run_validate(**context):
    extract_result = context["ti"].xcom_pull(task_ids="extract")
    return validate(extract_result)


def run_transform(**context):
    validation_result = context["ti"].xcom_pull(task_ids="validate")
    return transform(validation_result)


def run_load(**context):
    transform_result = context["ti"].xcom_pull(task_ids="transform")
    return load(transform_result)


def run_quality(**context):
    load_result = context["ti"].xcom_pull(task_ids="load")
    return quality_check(load_result)


def run_spark_mart(**context):
    quality_result = context["ti"].xcom_pull(task_ids="quality_check")
    return spark_mart(quality_result)


def run_report(**context):
    mart_result = context["ti"].xcom_pull(task_ids="spark_mart")
    return write_report(mart_result)


default_args = {
    "owner": "data-engineering-mentor",
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
    "execution_timeout": timedelta(minutes=20),
}

with DAG(
    dag_id="orders_final_pipeline",
    description="Local end-to-end orders pipeline: CSV, PostgreSQL, quality, Spark, Parquet",
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
    schedule="@daily",
    catchup=False,
    max_active_runs=1,
    default_args=default_args,
    tags=["final-project", "local", "etl"],
) as dag:
    extract_task = PythonOperator(task_id="extract", python_callable=run_extract)
    validate_task = PythonOperator(task_id="validate", python_callable=run_validate)
    transform_task = PythonOperator(task_id="transform", python_callable=run_transform)
    load_task = PythonOperator(task_id="load", python_callable=run_load)
    quality_task = PythonOperator(task_id="quality_check", python_callable=run_quality)
    spark_task = PythonOperator(task_id="spark_mart", python_callable=run_spark_mart)
    report_task = PythonOperator(task_id="report", python_callable=run_report)

    extract_task >> validate_task >> transform_task >> load_task >> quality_task >> spark_task >> report_task
