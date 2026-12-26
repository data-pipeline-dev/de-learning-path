import json
import logging
import os
from pathlib import Path
from uuid import uuid4

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

from src.extract import extract_customers, extract_orders
from src.load import load_to_postgres, save_outputs
from src.transform import validate_and_transform


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = PROJECT_ROOT / "data" / "raw"
LOG_DIR = PROJECT_ROOT / "logs"
REPORT_DIR = PROJECT_ROOT / "reports"


def create_db_engine():
    load_dotenv(PROJECT_ROOT / ".env")
    required = ["DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"]
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        raise RuntimeError(
            f"Missing environment variables: {', '.join(missing)}. "
            "Copy .env.example to .env and fill in your local database settings."
        )

    url = URL.create(
        "postgresql+psycopg2",
        username=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.environ["DB_HOST"],
        port=int(os.environ["DB_PORT"]),
        database=os.environ["DB_NAME"],
    )
    return create_engine(url, pool_pre_ping=True)


def configure_logging() -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=LOG_DIR / "etl.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        encoding="utf-8",
        force=True,
    )


def main() -> None:
    configure_logging()
    logger = logging.getLogger("etl")
    batch_id = str(uuid4())
    logger.info("Batch %s started", batch_id)

    orders = extract_orders(DATA_RAW / "orders.csv")
    customers = extract_customers(DATA_RAW / "customers.csv")
    accepted, rejected = validate_and_transform(orders, customers)

    save_outputs(accepted, rejected, PROJECT_ROOT)

    engine = create_db_engine()
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    load_result = load_to_postgres(accepted, engine)
    result = {
        "batch_id": batch_id,
        "received": len(orders),
        "accepted": len(accepted),
        "rejected": len(rejected),
        "accepted_amount": round(float(accepted["amount"].sum()), 2),
        **load_result,
    }

    if result["received"] != result["accepted"] + result["rejected"]:
        raise AssertionError("Reconciliation failed: received != accepted + rejected")

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    with (REPORT_DIR / "pipeline_summary.json").open("w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=2)

    logger.info("Batch %s completed: %s", batch_id, result)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    engine.dispose()


if __name__ == "__main__":
    main()
