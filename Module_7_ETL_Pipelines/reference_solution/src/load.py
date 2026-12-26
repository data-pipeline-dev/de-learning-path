import logging
from pathlib import Path

import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine

logger = logging.getLogger(__name__)


def save_outputs(
    accepted: pd.DataFrame,
    rejected: pd.DataFrame,
    project_root: Path,
) -> None:
    processed_dir = project_root / "data" / "processed"
    rejected_dir = project_root / "data" / "rejected"
    processed_dir.mkdir(parents=True, exist_ok=True)
    rejected_dir.mkdir(parents=True, exist_ok=True)

    accepted.drop(columns=["amount_num", "reject_reason"]).to_csv(
        processed_dir / "clean_orders.csv",
        index=False,
    )
    rejected.drop(columns=["amount_num"]).to_csv(
        rejected_dir / "rejected_orders.csv",
        index=False,
    )


def load_to_postgres(
    accepted: pd.DataFrame,
    engine: Engine,
) -> dict[str, int]:
    columns = [
        "order_id", "customer_id", "customer_name", "city", "amount", "status"
    ]
    incoming = accepted[columns].copy()
    incoming_ids = set(incoming["order_id"].astype(int))

    with engine.begin() as connection:
        connection.execute(text("TRUNCATE TABLE etl_training.orders_staging"))

        incoming.to_sql(
            "orders_staging",
            con=connection,
            schema="etl_training",
            if_exists="append",
            index=False,
        )

        existing_ids = set(
            connection.execute(
                text("SELECT order_id FROM etl_training.orders")
            ).scalars().all()
        )
        inserted = len(incoming_ids - existing_ids)
        updated = len(incoming_ids & existing_ids)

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

    logger.info(
        "Load completed: inserted=%s updated=%s target_rows=%s",
        inserted, updated, target_count,
    )
    return {
        "inserted": inserted,
        "updated": updated,
        "target_rows": target_count,
    }
