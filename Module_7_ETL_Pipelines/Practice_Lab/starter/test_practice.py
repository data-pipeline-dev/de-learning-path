from datetime import date
from decimal import Decimal
from pathlib import Path
import pytest
import practice as p


def test_01_contract_detects_missing_required_column():
    contract = {"fields": [
        {"name": "order_id", "required": True},
        {"name": "customer_id", "required": True},
        {"name": "amount", "required": True},
        {"name": "order_date", "required": True},
    ]}
    assert p.validate_contract(["order_id", "customer_id", "amount"], contract) == ["order_date"]


def test_02_watermark_changes_only_after_success(db_schema):
    conn, schema = db_schema
    p.initialize_etl_state(conn, schema, "orders", date(2026, 1, 31))
    p.update_watermark(conn, schema, "orders", date(2026, 2, 2), load_succeeded=False)
    with conn.cursor() as cur:
        cur.execute(f'SELECT watermark FROM "{schema}".etl_state WHERE pipeline_name=%s', ("orders",))
        assert cur.fetchone()[0] == date(2026, 1, 31)
    p.update_watermark(conn, schema, "orders", date(2026, 2, 2), load_succeeded=True)
    with conn.cursor() as cur:
        cur.execute(f'SELECT watermark FROM "{schema}".etl_state WHERE pipeline_name=%s', ("orders",))
        assert cur.fetchone()[0] == date(2026, 2, 2)


def test_03_half_open_intervals_have_no_overlap():
    values = ["2026-01-31T23:59:59", "2026-02-01T00:00:00", "2026-02-28T23:59:59"]
    first = [p.in_half_open_window(v, "2026-01-01", "2026-02-01") for v in values]
    second = [p.in_half_open_window(v, "2026-02-01", "2026-03-01") for v in values]
    assert first == [True, False, False]
    assert second == [False, True, True]


def test_04_raw_copy_preserves_bytes_and_manifest(tmp_path):
    source = tmp_path / "orders.csv"
    source.write_text("order_id,customer_id,amount\n1001,C01,125.50\n1002,C02,80.00\n1003,C01,45.00\n", encoding="utf-8")
    manifest = p.copy_to_raw(source, tmp_path / "raw", "run-001")
    copied = tmp_path / "raw" / "run-001" / "orders.csv"
    assert copied.read_bytes() == source.read_bytes()
    assert manifest["row_count"] == 3
    assert manifest["checksum"]


def test_05_pagination_collects_every_page_in_order():
    pages = {
        None: {"records": [1001, 1002], "next_cursor": "p2"},
        "p2": {"records": [1003], "next_cursor": "p3"},
        "p3": {"records": [1004, 1005], "next_cursor": None},
    }
    calls = []
    def fetch(cursor):
        calls.append(cursor)
        return pages[cursor]
    assert p.fetch_all_pages(fetch) == [1001, 1002, 1003, 1004, 1005]
    assert calls == [None, "p2", "p3"]


def test_06_transform_is_deterministic_and_does_not_mutate_input():
    row = {"order_id": "1001", "amount": "125.50", "status": " paid "}
    original = row.copy()
    expected = {"order_id": 1001, "amount": Decimal("125.50"), "status": "paid"}
    assert p.transform_order(row) == expected
    assert p.transform_order(row) == expected
    assert row == original


def test_07_quarantine_preserves_rejected_rows_and_reconciliation():
    rows = [
        {"order_id": "1001", "customer_id": "C01", "amount": "125.50"},
        {"order_id": "1002", "customer_id": "C02", "amount": "80.00"},
        {"order_id": "1003", "customer_id": "C01", "amount": "45.00"},
        {"order_id": "1004", "customer_id": "C99", "amount": "-10.00"},
        {"order_id": "", "customer_id": "C02", "amount": "30.00"},
    ]
    accepted, rejected = p.split_orders(rows, "run-007")
    assert len(accepted) == 3
    assert len(rejected) == 2
    assert all({"raw_record", "reason", "rule_name", "run_id"} <= set(r) for r in rejected)
    assert all(r["run_id"] == "run-007" for r in rejected)
    assert len(accepted) + len(rejected) == len(rows)


def test_08_staging_keeps_all_rows_and_target_only_valid_rows(db_schema):
    conn, schema = db_schema
    rows = [
        {"order_id": "1001", "customer_id": "C01", "amount": "125.50"},
        {"order_id": "1002", "customer_id": "C02", "amount": "80.00"},
        {"order_id": "1003", "customer_id": "C01", "amount": "45.00"},
        {"order_id": "1004", "customer_id": "C99", "amount": "-10.00"},
        {"order_id": "", "customer_id": "C02", "amount": "30.00"},
    ]
    accepted, _ = p.split_orders(rows, "run-008")
    assert p.load_staging(conn, schema, rows) == 5
    assert p.upsert_target(conn, schema, accepted) == 3
    with conn.cursor() as cur:
        cur.execute(f'SELECT COUNT(*) FROM "{schema}".staging_orders')
        assert cur.fetchone()[0] == 5
        cur.execute(f'SELECT COUNT(*) FROM "{schema}".target_orders')
        assert cur.fetchone()[0] == 3


def test_09_upsert_is_idempotent(db_schema):
    conn, schema = db_schema
    rows = [
        {"order_id": "1001", "customer_id": "C01", "amount": "125.50"},
        {"order_id": "1002", "customer_id": "C02", "amount": "80.00"},
        {"order_id": "1003", "customer_id": "C01", "amount": "45.00"},
    ]
    assert p.upsert_target(conn, schema, rows) == 3
    assert p.upsert_target(conn, schema, rows) == 3
    with conn.cursor() as cur:
        cur.execute(f'SELECT COUNT(*) FROM "{schema}".target_orders')
        assert cur.fetchone()[0] == 3


def test_10_retry_retries_connection_error_only():
    calls = {"count": 0}
    def flaky():
        calls["count"] += 1
        if calls["count"] == 1:
            raise ConnectionError("temporary")
        return "connected"
    assert p.retry_call(flaky, max_retries=2, delay=0) == "connected"
    assert calls["count"] == 2

    def invalid():
        raise ValueError("bad data")
    with pytest.raises(ValueError):
        p.retry_call(invalid, max_retries=3, delay=0)


def test_11_backfill_arguments_are_parsed():
    args = p.parse_backfill_args(["--start-date", "2026-01-01", "--end-date", "2026-02-01"])
    assert args.start_date == date(2026, 1, 1)
    assert args.end_date == date(2026, 2, 1)


def test_12_reconciliation_checks_counts_target_and_amount():
    result = p.reconcile(5, 3, 2, 3, Decimal("250.50"))
    assert result["counts_match"] is True
    assert result["target_match"] is True
    assert result["amount_sum"] == Decimal("250.50")
    assert result["passed"] is True
    failed = p.reconcile(5, 3, 1, 2, Decimal("250.50"))
    assert failed["passed"] is False
