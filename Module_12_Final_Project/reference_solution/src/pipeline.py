from __future__ import annotations

import json
import logging
import math
import re
import shutil
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path("/opt/airflow")
DATA_ROOT = PROJECT_ROOT / "data"
STARTER = PROJECT_ROOT / "starter"
logger = logging.getLogger("final_project")


def _safe_run_key(run_id: str) -> str:
    return re.sub(r"[^A-Za-z0-9_-]", "_", run_id)[:80]


def extract(run_id: str) -> dict:
    run_key = _safe_run_key(run_id)
    raw_dir = DATA_ROOT / "raw" / run_key
    raw_dir.mkdir(parents=True, exist_ok=True)

    file_audit = []
    row_counts = {}
    for filename in ("orders.csv", "customers.csv"):
        source = STARTER / filename
        if not source.exists():
            raise FileNotFoundError(f"Starter file not found: {source}")
        destination = raw_dir / filename
        shutil.copy2(source, destination)

        source_hash = sha256(source.read_bytes()).hexdigest()
        raw_hash = sha256(destination.read_bytes()).hexdigest()
        if source_hash != raw_hash:
            raise IOError(f"Raw copy checksum mismatch for {filename}")

        frame = pd.read_csv(destination)
        row_counts[filename] = len(frame)
        file_audit.append({
            "file": filename,
            "row_count": len(frame),
            "size_bytes": destination.stat().st_size,
            "sha256": raw_hash,
            "status": "success",
        })

    orders = pd.read_csv(
        raw_dir / "orders.csv",
        dtype={"order_id": "string", "customer_id": "string"},
    )
    customers = pd.read_csv(
        raw_dir / "customers.csv",
        dtype={"customer_id": "string"},
    )
    required_orders = {"order_id", "customer_id", "amount", "status", "created_at"}
    required_customers = {"customer_id", "customer_name", "city"}
    if not required_orders.issubset(orders.columns):
        raise ValueError("orders.csv does not match the data contract")
    if not required_customers.issubset(customers.columns):
        raise ValueError("customers.csv does not match the data contract")

    report_dir = DATA_ROOT / "reports" / run_key
    report_dir.mkdir(parents=True, exist_ok=True)
    extract_report_path = report_dir / "extract_report.json"
    extract_report = {
        "run_id": run_id,
        "extracted_at": datetime.now(timezone.utc).isoformat(),
        "files": file_audit,
    }
    extract_report_path.write_text(
        json.dumps(extract_report, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    result = {
        "run_id": run_id,
        "run_key": run_key,
        "raw_dir": str(raw_dir),
        "received": len(orders),
        "customers": len(customers),
        "orders_source_rows": row_counts["orders.csv"],
        "customers_source_rows": row_counts["customers.csv"],
        "extract_report_path": str(extract_report_path),
    }
    logger.info("Extract completed: %s", result)
    return result


def validate(extract_result: dict) -> dict:
    raw_dir = Path(extract_result["raw_dir"])
    orders = pd.read_csv(
        raw_dir / "orders.csv",
        dtype={"order_id": "string", "customer_id": "string"},
    )
    customers = pd.read_csv(
        raw_dir / "customers.csv",
        dtype={"customer_id": "string"},
    )

    customers["customer_id"] = customers["customer_id"].astype("string").str.strip()
    if customers["customer_id"].isna().any() or customers["customer_id"].eq("").any():
        raise ValueError("customers.csv contains an empty customer_id")
    for required_text_column in ("customer_name", "city"):
        customers[required_text_column] = (
            customers[required_text_column].astype("string").str.strip()
        )
        if customers[required_text_column].isna().any() or customers[required_text_column].eq("").any():
            raise ValueError(f"customers.csv contains an empty {required_text_column}")

    if customers["customer_id"].duplicated().any():
        raise ValueError("customers.csv contains duplicate customer_id values")

    customer_ids = set(customers["customer_id"].dropna().astype(str))
    df = orders.copy()
    df["order_id"] = df["order_id"].astype("string").str.strip()
    df["order_id_num"] = pd.to_numeric(df["order_id"], errors="coerce")
    df["customer_id"] = df["customer_id"].astype("string").str.strip()
    df["amount_num"] = pd.to_numeric(df["amount"], errors="coerce")
    df["status"] = df["status"].astype("string").str.strip().str.lower()
    df["created_at_parsed"] = pd.to_datetime(df["created_at"], errors="coerce")

    seen: set[int] = set()
    reasons: list[str] = []
    allowed_statuses = {"paid", "pending", "failed"}

    for _, row in df.iterrows():
        row_reasons: list[str] = []
        order_id = row["order_id"]
        customer_id = row["customer_id"]
        order_id_num = row["order_id_num"]

        if pd.isna(order_id) or not str(order_id):
            row_reasons.append("missing order_id")
        elif pd.isna(order_id_num) or not float(order_id_num).is_integer():
            row_reasons.append("order_id must be an integer")
        elif int(order_id_num) in seen:
            row_reasons.append("duplicate order_id")
        else:
            seen.add(int(order_id_num))

        if pd.isna(customer_id) or not str(customer_id):
            row_reasons.append("missing customer_id")
        elif str(customer_id) not in customer_ids:
            row_reasons.append("unknown customer_id")

        if pd.isna(row["amount_num"]) or not math.isfinite(float(row["amount_num"])):
            row_reasons.append("amount is not numeric")
        elif row["amount_num"] <= 0:
            row_reasons.append("amount must be positive")

        if row["status"] not in allowed_statuses:
            row_reasons.append("invalid status")

        if pd.isna(row["created_at_parsed"]):
            row_reasons.append("invalid created_at")

        reasons.append("; ".join(row_reasons))

    df["reject_reason"] = reasons
    accepted = df[df["reject_reason"].eq("")].copy()
    rejected = df[~df["reject_reason"].eq("")].copy()

    accepted["order_id"] = accepted["order_id_num"].astype(int)
    accepted["amount"] = accepted["amount_num"].astype(float)
    accepted["created_at"] = accepted["created_at_parsed"].dt.strftime("%Y-%m-%d %H:%M:%S")

    run_key = extract_result["run_key"]
    accepted_dir = DATA_ROOT / "validated" / run_key
    rejected_dir = DATA_ROOT / "rejected" / run_key
    accepted_dir.mkdir(parents=True, exist_ok=True)
    rejected_dir.mkdir(parents=True, exist_ok=True)

    accepted_path = accepted_dir / "orders_accepted.csv"
    rejected_path = rejected_dir / "orders_rejected.csv"
    accepted.drop(columns=["order_id_num", "amount_num", "created_at_parsed", "reject_reason"]).to_csv(
        accepted_path, index=False
    )
    rejected.drop(columns=["order_id_num", "amount_num", "created_at_parsed"]).to_csv(
        rejected_path, index=False
    )

    result = {
        **extract_result,
        "accepted": len(accepted),
        "rejected": len(rejected),
        "accepted_amount": round(float(accepted["amount"].sum()), 2),
        "accepted_path": str(accepted_path),
        "rejected_path": str(rejected_path),
    }
    if result["received"] != result["accepted"] + result["rejected"]:
        raise AssertionError("received != accepted + rejected")
    logger.info("Validate completed: %s", result)
    return result


def transform(validation_result: dict) -> dict:
    accepted = pd.read_csv(
        validation_result["accepted_path"],
        dtype={"customer_id": "string"},
    )
    customers = pd.read_csv(
        Path(validation_result["raw_dir"]) / "customers.csv",
        dtype={"customer_id": "string"},
    )

    enriched = accepted.merge(
        customers[["customer_id", "customer_name", "city"]],
        on="customer_id",
        how="left",
        validate="many_to_one",
    )
    if enriched["city"].isna().any() or enriched["customer_name"].isna().any():
        raise ValueError("Accepted order has no matching customer details")

    output_dir = DATA_ROOT / "processed" / validation_result["run_key"]
    output_dir.mkdir(parents=True, exist_ok=True)
    processed_path = output_dir / "orders_clean.csv"
    enriched.to_csv(processed_path, index=False)

    result = {
        **validation_result,
        "processed_path": str(processed_path),
        "transformed_rows": len(enriched),
    }
    logger.info("Transform completed: %s", result)
    return result


def load(transform_result: dict) -> dict:
    from airflow.providers.postgres.hooks.postgres import PostgresHook
    from psycopg2.extras import execute_values

    accepted = pd.read_csv(transform_result["processed_path"])
    rows = [
        (
            int(row.order_id),
            str(row.customer_id),
            str(row.customer_name),
            str(row.city),
            float(row.amount),
            str(row.status),
            str(row.created_at),
        )
        for row in accepted.itertuples(index=False)
    ]

    hook = PostgresHook(postgres_conn_id="postgres_training")
    connection = hook.get_conn()
    try:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute("TRUNCATE TABLE etl_training.orders_staging")
                execute_values(
                    cursor,
                    """
                    INSERT INTO etl_training.orders_staging
                    (order_id, customer_id, customer_name, city, amount, status, created_at)
                    VALUES %s
                    """,
                    rows,
                )

                cursor.execute("SELECT order_id FROM etl_training.orders")
                existing_ids = {row[0] for row in cursor.fetchall()}
                incoming_ids = {row[0] for row in rows}
                inserted = len(incoming_ids - existing_ids)
                updated = len(incoming_ids & existing_ids)

                cursor.execute("""
                    INSERT INTO etl_training.orders
                    (order_id, customer_id, customer_name, city, amount, status, created_at, loaded_at)
                    SELECT order_id, customer_id, customer_name, city, amount, status, created_at, NOW()
                    FROM etl_training.orders_staging
                    ON CONFLICT (order_id) DO UPDATE SET
                        customer_id = EXCLUDED.customer_id,
                        customer_name = EXCLUDED.customer_name,
                        city = EXCLUDED.city,
                        amount = EXCLUDED.amount,
                        status = EXCLUDED.status,
                        created_at = EXCLUDED.created_at,
                        loaded_at = NOW()
                """)
                cursor.execute("SELECT COUNT(*) FROM etl_training.orders")
                target_rows = cursor.fetchone()[0]
                cursor.execute("""
                    INSERT INTO etl_training.pipeline_audit
                    (run_id, received, accepted, rejected, inserted, updated)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    ON CONFLICT (run_id) DO UPDATE SET
                        received = EXCLUDED.received,
                        accepted = EXCLUDED.accepted,
                        rejected = EXCLUDED.rejected,
                        inserted = EXCLUDED.inserted,
                        updated = EXCLUDED.updated,
                        run_at = NOW()
                """, (
                    transform_result["run_id"],
                    transform_result["received"],
                    transform_result["accepted"],
                    transform_result["rejected"],
                    inserted,
                    updated,
                ))
    finally:
        connection.close()

    result = {
        **transform_result,
        "inserted": inserted,
        "updated": updated,
        "target_rows": target_rows,
    }
    logger.info("Load completed: %s", result)
    return result


def quality_check(load_result: dict) -> dict:
    from airflow.providers.postgres.hooks.postgres import PostgresHook

    hook = PostgresHook(postgres_conn_id="postgres_training")
    row = hook.get_first("""
        SELECT
            COUNT(*) AS row_count,
            COUNT(DISTINCT order_id) AS unique_orders,
            COALESCE(SUM(amount), 0) AS total_amount
        FROM etl_training.orders
    """)
    row_count, unique_orders, total_amount = row
    if load_result["received"] != load_result["accepted"] + load_result["rejected"]:
        raise AssertionError("Input reconciliation failed")
    if row_count != load_result["accepted"] or unique_orders != load_result["accepted"]:
        raise AssertionError(f"Unexpected target row counts: {row_count}, {unique_orders}")
    if round(float(total_amount), 2) != load_result["accepted_amount"]:
        raise AssertionError(f"Unexpected target amount: {total_amount}")

    result = {
        **load_result,
        "quality_passed": True,
        "target_unique_orders": unique_orders,
        "target_amount": round(float(total_amount), 2),
    }
    logger.info("Quality check passed: %s", result)
    return result


def spark_mart(quality_result: dict) -> dict:
    from pyspark.sql import SparkSession, functions as F

    spark = (
        SparkSession.builder
        .appName("DataEngineeringMentorFinalMart")
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "4")
        .getOrCreate()
    )
    try:
        df = spark.read.option("header", True).option("inferSchema", True).csv(
            quality_result["processed_path"]
        )
        mart = (
            df.withColumn("order_month", F.substring("created_at", 1, 7))
            .groupBy("order_month", "city", "status")
            .agg(
                F.count("*").alias("order_count"),
                F.sum("amount").alias("total_amount"),
            )
            .orderBy("order_month", "city", "status")
        )
        output = DATA_ROOT / "mart" / quality_result["run_key"]
        output.parent.mkdir(parents=True, exist_ok=True)
        mart.coalesce(1).write.mode("overwrite").parquet(str(output))
        return {**quality_result, "parquet_path": str(output)}
    finally:
        spark.stop()


def write_report(result: dict) -> dict:
    report_dir = DATA_ROOT / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    path = report_dir / f"{result['run_key']}.json"
    report = {
        key: value for key, value in result.items()
        if key not in {"raw_dir", "accepted_path", "rejected_path", "processed_path"}
    }
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    logger.info("Report written: %s", path)
    return {**result, "report_path": str(path)}
