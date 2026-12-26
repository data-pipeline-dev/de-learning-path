from datetime import datetime
from decimal import Decimal
import pytest
import practice as p


def test_01_completeness():
    values = ["C01", "C02", "C03", "C04", "C05", "C06", "C07", "C08", None, ""]
    assert p.completeness(values) == pytest.approx(0.8)
    assert p.completeness([]) == 0


def test_02_uniqueness():
    assert p.duplicate_keys([101, 102, 103, 103, 104]) == [103]
    assert p.duplicate_keys(["a", "b", "a", "b", "a"]) == ["a", "b"]


def test_03_data_contract():
    contract = {
        "required": ["order_id", "customer_id", "amount", "status"],
        "types": {"order_id": int, "customer_id": str, "amount": (int, float, Decimal), "status": str},
        "allowed": {"status": ["new", "paid", "failed"]},
    }
    valid = {"order_id": 1001, "customer_id": "C01", "amount": Decimal("125.50"), "status": "paid"}
    invalid = {"order_id": None, "customer_id": "C01", "amount": "bad", "status": "unknown"}
    assert p.validate_contract(valid, contract) == []
    issues = p.validate_contract(invalid, contract)
    assert {"missing_order_id", "invalid_amount", "invalid_status"} <= set(issues)


def test_04_reject_vs_warning():
    assert p.evaluate_row({"order_id": 1001, "comment": ""}) == {
        "accepted": True, "blocking_errors": [], "warnings": ["empty_optional_comment"]
    }
    result = p.evaluate_row({"order_id": None, "comment": ""})
    assert result["accepted"] is False
    assert "missing_order_id" in result["blocking_errors"]
    assert "empty_optional_comment" in result["warnings"]


def test_05_quarantine_is_auditable_and_preserves_raw_record():
    raw = {"order_id": 1002, "amount": "-5"}
    result = p.quarantine_record(raw, "positive_amount", "amount must be > 0", "run-005",
                                datetime(2026, 12, 1, 10, 30))
    assert result["raw_record"] == raw
    assert result["rule_name"] == "positive_amount"
    assert result["reason"] == "amount must be > 0"
    assert result["run_id"] == "run-005"
    assert result["timestamp"] == datetime(2026, 12, 1, 10, 30)


@pytest.mark.parametrize("value", [1, 0.01, Decimal("125.50")])
def test_06_positive_amount_is_valid(value):
    assert p.validate_amount(value) is True


@pytest.mark.parametrize("value", [0, -1, None, "not-a-number"])
def test_06_invalid_amount_is_rejected(value):
    assert p.validate_amount(value) is False


def test_07_postgres_integration_round_trip(db_schema):
    conn, schema = db_schema
    rows = [{"order_id": 1, "customer_id": "C01"}, {"order_id": 2, "customer_id": "C02"}]
    assert p.round_trip_test_rows(conn, schema, rows) == rows


def test_08_reconciliation_invariant():
    assert p.reconcile_counts(5, 3, 2) is True
    assert p.reconcile_counts(5, 3, 1) is False


def test_09_schema_drift_invalid_amount_is_quarantined():
    rows = [
        {"order_id": "1001", "customer_id": "C01", "amount": "125.50"},
        {"order_id": "1002", "customer_id": "C02", "amount": "not-a-number"},
        {"order_id": "1003", "customer_id": "C03", "amount": "80.00"},
    ]
    accepted, rejected = p.parse_order_rows(rows)
    assert [row["order_id"] for row in accepted] == ["1001", "1003"]
    assert len(rejected) == 1
    assert rejected[0]["order_id"] == "1002"
    assert rejected[0]["reason"] == "invalid_amount"


def test_10_quality_metrics_are_separate_numeric_values():
    rows = [
        {"order_id": 1, "customer_id": "C01", "accepted": True},
        {"order_id": 2, "customer_id": None, "accepted": False},
        {"order_id": 2, "customer_id": "C03", "accepted": False},
    ]
    assert p.quality_metrics(rows) == {
        "rejected_count": 2, "null_customer_count": 1, "duplicate_order_count": 1
    }


def test_11_regression_negative_amount_never_passes():
    assert p.validate_amount(125.50) is True
    assert p.validate_amount(-10) is False


def test_12_publish_gate_requires_all_conditions():
    assert p.can_publish(True, 5, 3, 2, 3) is True
    assert p.can_publish(False, 5, 3, 2, 3) is False
    assert p.can_publish(True, 5, 3, 1, 3) is False
    assert p.can_publish(True, 5, 0, 5, 0) is False
    assert p.can_publish(True, 5, 3, 2, 2) is False
