from csv import DictReader, DictWriter
from datetime import timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path

import pendulum
from airflow import DAG
from airflow.exceptions import AirflowException
from airflow.operators.python import PythonOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook

DAG_DIR = Path(__file__).resolve().parent
DATA_DIR = DAG_DIR / "data"
ORDERS_FILE = DATA_DIR / "orders.csv"
CUSTOMERS_FILE = DATA_DIR / "customers.csv"
OUTPUT_DIR = DATA_DIR / "output"
ALLOWED_STATUSES = {"paid", "pending", "failed"}


def check_source():
    for path in (ORDERS_FILE, CUSTOMERS_FILE):
        if not path.exists():
            raise FileNotFoundError(f"Required input file not found: {path}")

    with ORDERS_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        reader = DictReader(file)
        required = {"order_id", "customer_id", "amount", "status"}
        if not required.issubset(reader.fieldnames or []):
            raise AirflowException("orders.csv does not match the required schema")

    with CUSTOMERS_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        reader = DictReader(file)
        required = {"customer_id", "customer_name", "city"}
        if not required.issubset(reader.fieldnames or []):
            raise AirflowException("customers.csv does not match the required schema")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    return {
        "orders_file": str(ORDERS_FILE),
        "customers_file": str(CUSTOMERS_FILE),
        "output_dir": str(OUTPUT_DIR),
    }


def transform(**context):
    source = context["ti"].xcom_pull(task_ids="check_source")
    with open(source["customers_file"], encoding="utf-8-sig", newline="") as file:
        customer_rows = list(DictReader(file))

    customers = {}
    for row in customer_rows:
        customer_id = str(row.get("customer_id") or "").strip()
        customer_name = str(row.get("customer_name") or "").strip()
        city = str(row.get("city") or "").strip()
        if not customer_id or customer_id in customers:
            raise AirflowException("customers.csv has an empty or duplicate customer_id")
        if not customer_name or not city:
            raise AirflowException("customers.csv has an empty customer_name or city")
        customers[customer_id] = {
            "customer_name": customer_name,
            "city": city,
        }

    with open(source["orders_file"], encoding="utf-8-sig", newline="") as file:
        order_rows = list(DictReader(file))

    accepted = []
    rejected = []
    seen_order_ids = set()

    for row in order_rows:
        order_id = str(row.get("order_id") or "").strip()
        customer_id = str(row.get("customer_id") or "").strip()
        amount_raw = str(row.get("amount") or "").strip()
        status = str(row.get("status") or "").strip().lower()
        reasons = []

        if not order_id:
            reasons.append("missing order_id")
        elif not order_id.isdigit():
            reasons.append("order_id must be an integer")
        elif int(order_id) in seen_order_ids:
            reasons.append("duplicate order_id")
        else:
            seen_order_ids.add(int(order_id))

        if not customer_id:
            reasons.append("missing customer_id")
        elif customer_id not in customers:
            reasons.append("unknown customer_id")

        try:
            amount = Decimal(amount_raw)
        except (InvalidOperation, AttributeError):
            amount = None
            reasons.append("amount is not numeric")

        if amount is not None and not amount.is_finite():
            reasons.append("amount must be finite")
        elif amount is not None and amount <= 0:
            reasons.append("amount must be positive")

        if status not in ALLOWED_STATUSES:
            reasons.append("invalid status")

        if reasons:
            rejected.append({
                "order_id": order_id,
                "customer_id": customer_id,
                "amount": amount_raw,
                "status": status,
                "reject_reason": "; ".join(reasons),
            })
        else:
            customer = customers[customer_id]
            accepted.append({
                "order_id": int(order_id),
                "customer_id": customer_id,
                "customer_name": customer["customer_name"],
                "city": customer["city"],
                "amount": str(amount),
                "status": status,
            })

    accepted_path = OUTPUT_DIR / "clean_orders.csv"
    rejected_path = OUTPUT_DIR / "rejected_orders.csv"

    accepted_fields = [
        "order_id", "customer_id", "customer_name", "city", "amount", "status"
    ]
    with accepted_path.open("w", encoding="utf-8", newline="") as file:
        writer = DictWriter(file, fieldnames=accepted_fields)
        writer.writeheader()
        writer.writerows(accepted)

    rejected_fields = ["order_id", "customer_id", "amount", "status", "reject_reason"]
    with rejected_path.open("w", encoding="utf-8", newline="") as file:
        writer = DictWriter(file, fieldnames=rejected_fields)
        writer.writeheader()
        writer.writerows(rejected)

    accepted_amount = sum((Decimal(row["amount"]) for row in accepted), Decimal("0"))
    result = {
        **source,
        "received": len(order_rows),
        "accepted": len(accepted),
        "rejected": len(rejected),
        "accepted_amount": str(accepted_amount),
        "accepted_path": str(accepted_path),
        "rejected_path": str(rejected_path),
    }
    if result["received"] != result["accepted"] + result["rejected"]:
        raise AirflowException("Reconciliation failed: received != accepted + rejected")
    return result


def load(**context):
    transformed = context["ti"].xcom_pull(task_ids="transform")
    with open(transformed["accepted_path"], encoding="utf-8", newline="") as file:
        rows = list(DictReader(file))

    values = [
        (
            int(row["order_id"]),
            row["customer_id"],
            row["customer_name"],
            row["city"],
            Decimal(row["amount"]),
            row["status"],
        )
        for row in rows
    ]

    hook = PostgresHook(postgres_conn_id="postgres_training")
    connection = hook.get_conn()
    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.executemany(
                    """
                    INSERT INTO airflow_training.orders
                        (order_id, customer_id, customer_name, city, amount, status)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    ON CONFLICT (order_id) DO UPDATE SET
                        customer_id = EXCLUDED.customer_id,
                        customer_name = EXCLUDED.customer_name,
                        city = EXCLUDED.city,
                        amount = EXCLUDED.amount,
                        status = EXCLUDED.status
                    """,
                    values,
                )
                cursor.execute("SELECT COUNT(*) FROM airflow_training.orders")
                target_rows = cursor.fetchone()[0]
    finally:
        connection.close()

    return {**transformed, "target_rows": target_rows}


def quality_check(**context):
    loaded = context["ti"].xcom_pull(task_ids="load")
    hook = PostgresHook(postgres_conn_id="postgres_training")
    row = hook.get_first(
        """
        SELECT COUNT(*), COUNT(DISTINCT order_id), COALESCE(SUM(amount), 0)
        FROM airflow_training.orders
        """
    )
    row_count, unique_orders, total_amount = row

    with open(loaded["accepted_path"], encoding="utf-8", newline="") as file:
        expected_ids = {int(row["order_id"]) for row in DictReader(file)}
    target_ids = {
        row[0] for row in hook.get_records("SELECT order_id FROM airflow_training.orders")
    }

    if loaded["received"] != loaded["accepted"] + loaded["rejected"]:
        raise AirflowException("Input reconciliation failed")
    if row_count != 6 or unique_orders != 6:
        raise AirflowException(f"Expected 6 unique target rows, got {row_count}/{unique_orders}")
    if target_ids != expected_ids:
        raise AirflowException("Target order IDs do not match the accepted input IDs")
    if Decimal(str(total_amount)) != Decimal("3990.00"):
        raise AirflowException(f"Expected amount 3990.00, got {total_amount}")

    return {
        "status": "passed",
        "received": loaded["received"],
        "accepted": loaded["accepted"],
        "rejected": loaded["rejected"],
        "target_rows": row_count,
        "target_amount": str(total_amount),
    }


default_args = {
    "owner": "data-engineering-mentor",
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}

with DAG(
    dag_id="orders_postgres_integration",
    description="Load validated CSV orders into PostgreSQL and verify idempotency",
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
    schedule=None,
    catchup=False,
    max_active_runs=1,
    default_args=default_args,
    tags=["airflow", "postgres", "integration"],
) as dag:
    check_source_task = PythonOperator(
        task_id="check_source",
        python_callable=check_source,
    )
    transform_task = PythonOperator(
        task_id="transform",
        python_callable=transform,
    )
    load_task = PythonOperator(
        task_id="load",
        python_callable=load,
    )
    quality_task = PythonOperator(
        task_id="quality_check",
        python_callable=quality_check,
    )

    check_source_task >> transform_task >> load_task >> quality_task
