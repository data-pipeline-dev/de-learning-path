import logging

import pandas as pd

logger = logging.getLogger(__name__)
ALLOWED_STATUSES = {"paid", "pending"}


def validate_and_transform(
    orders: pd.DataFrame,
    customers: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    required_order_columns = {"order_id", "customer_id", "amount", "status"}
    missing = required_order_columns - set(orders.columns)
    if missing:
        raise ValueError(f"orders.csv is missing columns: {sorted(missing)}")

    required_customer_columns = {"customer_id", "customer_name", "city"}
    missing = required_customer_columns - set(customers.columns)
    if missing:
        raise ValueError(f"customers.csv is missing columns: {sorted(missing)}")

    if customers["customer_id"].duplicated().any():
        raise ValueError("customers.csv contains duplicate customer_id values")

    df = orders.copy()
    df["order_id"] = df["order_id"].astype("string").str.strip()
    df["customer_id"] = df["customer_id"].astype("string").str.strip()
    df["amount_num"] = pd.to_numeric(df["amount"], errors="coerce")

    customer_ids = set(customers["customer_id"].dropna().astype(str))
    seen_order_ids: set[str] = set()
    all_reasons: list[str] = []

    for _, row in df.iterrows():
        reasons: list[str] = []
        order_id = row["order_id"]
        customer_id = row["customer_id"]

        if pd.isna(order_id) or not str(order_id):
            reasons.append("missing order_id")
        elif str(order_id) in seen_order_ids:
            reasons.append("duplicate order_id")
        else:
            seen_order_ids.add(str(order_id))

        if pd.isna(customer_id) or not str(customer_id):
            reasons.append("missing customer_id")
        elif str(customer_id) not in customer_ids:
            reasons.append("unknown customer_id")

        if pd.isna(row["amount_num"]):
            reasons.append("amount is not numeric")
        elif row["amount_num"] <= 0:
            reasons.append("amount must be positive")

        if row["status"] not in ALLOWED_STATUSES:
            reasons.append("invalid status")

        all_reasons.append("; ".join(reasons))

    df["reject_reason"] = all_reasons
    accepted = df[df["reject_reason"].eq("")].copy()
    rejected = df[~df["reject_reason"].eq("")].copy()

    accepted["order_id"] = accepted["order_id"].astype(int)
    accepted["amount"] = accepted["amount_num"].astype(float)
    accepted = accepted.merge(
        customers[["customer_id", "customer_name", "city"]],
        on="customer_id",
        how="left",
        validate="many_to_one",
    )

    if accepted["city"].isna().any():
        raise ValueError("A valid order has no matching customer")

    logger.info(
        "Validation completed: received=%s accepted=%s rejected=%s",
        len(df), len(accepted), len(rejected),
    )
    return accepted, rejected
