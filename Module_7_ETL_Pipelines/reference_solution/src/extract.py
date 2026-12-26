from pathlib import Path
import logging

import pandas as pd

logger = logging.getLogger(__name__)


def extract_orders(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Orders file not found: {path}")
    orders = pd.read_csv(
        path,
        dtype={"order_id": "string", "customer_id": "string"},
    )
    logger.info("Extracted %s order rows", len(orders))
    return orders


def extract_customers(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Customers file not found: {path}")
    customers = pd.read_csv(
        path,
        dtype={"customer_id": "string"},
    )
    logger.info("Extracted %s customer rows", len(customers))
    return customers
