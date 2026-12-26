"""Module 9 — Spark practice. Implement the functions below."""
from pathlib import Path


def build_orders(spark, row_count=100_000):
    """Create order_id, region, order_date and amount columns using the lab's deterministic rules."""
    raise NotImplementedError


def lazy_filter_select(df):
    """Return a filtered projection without triggering an action."""
    raise NotImplementedError


def count_rows(df):
    """Trigger and return the row count."""
    raise NotImplementedError


def aggregate_region_revenue(df):
    """Return region and revenue columns aggregated by region."""
    raise NotImplementedError


def spark_runtime_info(spark):
    """Return master and application_id."""
    raise NotImplementedError


def write_read_parquet(df, path):
    """Write DataFrame to Parquet and read it back."""
    raise NotImplementedError


def safe_preview(df, limit=20):
    """Return a DataFrame with at most limit rows; do not collect all rows."""
    raise NotImplementedError


def build_skewed_orders(spark, row_count=1000):
    """Create a skewed customer_id distribution with a dominant HOT key."""
    raise NotImplementedError


def broadcast_dimension_join(fact, dimension):
    """Join fact and dimension using a broadcast hint."""
    raise NotImplementedError


def partition_counts(df, target_partitions):
    """Return (before, after_repartition, after_coalesce) partition counts."""
    raise NotImplementedError


def read_orders_csv(spark, path):
    """Read CSV using an explicit StructType schema and reject malformed records."""
    raise NotImplementedError
