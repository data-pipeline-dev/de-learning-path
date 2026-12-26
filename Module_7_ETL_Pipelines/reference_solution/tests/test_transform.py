from pathlib import Path

from src.extract import extract_customers, extract_orders
from src.transform import validate_and_transform


def test_starter_dataset_quality_counts():
    root = Path(__file__).resolve().parents[2]
    orders = extract_orders(root / "starter" / "orders.csv")
    customers = extract_customers(root / "starter" / "customers.csv")

    accepted, rejected = validate_and_transform(orders, customers)

    assert len(orders) == 8
    assert len(accepted) == 6
    assert len(rejected) == 2
    assert round(float(accepted["amount"].sum()), 2) == 3990.00
    assert set(rejected["reject_reason"]) == {
        "amount is not numeric",
        "amount must be positive",
    }
