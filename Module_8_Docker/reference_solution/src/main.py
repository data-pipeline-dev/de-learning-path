import logging
import os
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"
LOGS = BASE / "logs"
LOGS.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOGS / "etl.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8",
    force=True,
)
logger = logging.getLogger("docker_etl")

ALLOWED_STATUSES = {"paid", "pending"}


def make_engine():
    url = URL.create(
        "postgresql+psycopg2",
        username=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.getenv("DB_HOST", "db"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.environ["DB_NAME"],
    )
    return create_engine(url, pool_pre_ping=True)


def run():
    orders_path = DATA / "raw" / "orders.csv"
    customers_path = DATA / "raw" / "customers.csv"
    if not orders_path.exists() or not customers_path.exists():
        raise FileNotFoundError("Place orders.csv and customers.csv in data/raw/")

    orders = pd.read_csv(
        orders_path,
        dtype={"order_id": "string", "customer_id": "string"},
    )
    customers = pd.read_csv(
        customers_path,
        dtype={"customer_id": "string"},
    )
    customer_ids = set(customers["customer_id"].dropna().astype(str))

    orders["order_id"] = orders["order_id"].astype("string").str.strip()
    orders["customer_id"] = orders["customer_id"].astype("string").str.strip()
    orders["amount_num"] = pd.to_numeric(orders["amount"], errors="coerce")

    seen = set()
    reasons = []
    for _, row in orders.iterrows():
        row_reasons = []
        order_id = row["order_id"]
        customer_id = row["customer_id"]

        if pd.isna(order_id) or not str(order_id):
            row_reasons.append("missing order_id")
        elif str(order_id) in seen:
            row_reasons.append("duplicate order_id")
        else:
            seen.add(str(order_id))

        if pd.isna(customer_id) or not str(customer_id):
            row_reasons.append("missing customer_id")
        elif str(customer_id) not in customer_ids:
            row_reasons.append("unknown customer_id")

        if pd.isna(row["amount_num"]):
            row_reasons.append("amount is not numeric")
        elif row["amount_num"] <= 0:
            row_reasons.append("amount must be positive")

        if row["status"] not in ALLOWED_STATUSES:
            row_reasons.append("invalid status")

        reasons.append("; ".join(row_reasons))

    orders["reject_reason"] = reasons
    accepted = orders[orders["reject_reason"].eq("")].copy()
    rejected = orders[~orders["reject_reason"].eq("")].copy()

    accepted["order_id"] = accepted["order_id"].astype(int)
    accepted["amount"] = accepted["amount_num"].astype(float)
    accepted = accepted.merge(
        customers[["customer_id", "customer_name", "city"]],
        on="customer_id",
        how="left",
        validate="many_to_one",
    )

    (DATA / "processed").mkdir(parents=True, exist_ok=True)
    (DATA / "rejected").mkdir(parents=True, exist_ok=True)
    accepted.drop(columns=["amount_num", "reject_reason"]).to_csv(
        DATA / "processed" / "clean_orders.csv", index=False
    )
    rejected.drop(columns=["amount_num"]).to_csv(
        DATA / "rejected" / "rejected_orders.csv", index=False
    )

    engine = make_engine()
    with engine.begin() as connection:
        connection.execute(text("TRUNCATE TABLE etl_training.orders_staging"))
        accepted[
            ["order_id", "customer_id", "customer_name", "city", "amount", "status"]
        ].to_sql(
            "orders_staging",
            con=connection,
            schema="etl_training",
            if_exists="append",
            index=False,
        )
        existing = set(
            connection.execute(
                text("SELECT order_id FROM etl_training.orders")
            ).scalars().all()
        )
        incoming = set(accepted["order_id"].astype(int))
        inserted = len(incoming - existing)
        updated = len(incoming & existing)

        connection.execute(text("""
            INSERT INTO etl_training.orders
                (order_id, customer_id, customer_name, city, amount, status, loaded_at)
            SELECT
                order_id, customer_id, customer_name, city, amount, status, NOW()
            FROM etl_training.orders_staging
            ON CONFLICT (order_id) DO UPDATE SET
                customer_id = EXCLUDED.customer_id,
                customer_name = EXCLUDED.customer_name,
                city = EXCLUDED.city,
                amount = EXCLUDED.amount,
                status = EXCLUDED.status,
                loaded_at = NOW()
        """))
        target_count = connection.execute(
            text("SELECT COUNT(*) FROM etl_training.orders")
        ).scalar_one()

    result = {
        "received": len(orders),
        "accepted": len(accepted),
        "rejected": len(rejected),
        "accepted_amount": round(float(accepted["amount"].sum()), 2),
        "inserted": inserted,
        "updated": updated,
        "target_rows": target_count,
    }
    if result["received"] != result["accepted"] + result["rejected"]:
        raise AssertionError("Reconciliation failed")

    logger.info("ETL completed: %s", result)
    print(result)
    engine.dispose()


if __name__ == "__main__":
    run()
