import pandas as pd
import pytest
import practice as p


def fresh():
    return p.orders.copy(deep=True), p.customers.copy(deep=True)


def test_01_dataframe_shape():
    orders, customers = fresh()
    assert p.task_01(orders, customers) == (8, 5)


def test_02_paid_orders():
    orders, customers = fresh()
    result = p.task_02(orders, customers)
    assert result["order_id"].tolist() == [101, 102, 104, 105, 106, 108]
    assert list(result.columns) == list(orders.columns)


def test_03_valid_paid_revenue():
    orders, customers = fresh()
    assert p.task_03(orders, customers) == pytest.approx(1720)


def test_04_missing_values():
    orders, customers = fresh()
    result = p.task_04(orders, customers)
    assert result["amount"] == 1
    assert int(result.sum()) == 1


def test_05_rejected_rows():
    orders, customers = fresh()
    result = p.task_05(orders, customers)
    assert result["order_id"].tolist() == [107, 108]


def test_06_tax_column_and_no_mutation():
    orders, customers = fresh()
    original = orders.copy(deep=True)
    result = p.task_06(orders, customers)
    assert result.loc[result.order_id == 101, "amount_with_tax"].iloc[0] == pytest.approx(144)
    assert "amount_with_tax" not in orders.columns
    pd.testing.assert_frame_equal(orders, original)


def test_07_revenue_by_status():
    orders, customers = fresh()
    result = p.task_07(orders, customers)
    actual = dict(zip(result["status"], result["amount"]))
    assert actual == {"failed": 0.0, "paid": 1700.0, "pending": 80.0}
    assert result["status"].tolist() == sorted(result["status"].tolist())


def test_08_left_join():
    orders, customers = fresh()
    result = p.task_08(orders, customers)
    assert len(result) == 8
    assert result.loc[result.order_id == 101, "customer_name"].iloc[0] == "Anna"
    assert result["customer_name"].isna().sum() == 0


def test_09_customer_key_uniqueness():
    orders, customers = fresh()
    assert p.task_09(orders, customers) is True
    duplicated = pd.concat([customers, customers.iloc[[0]]], ignore_index=True)
    assert p.task_09(orders, duplicated) is False


def test_10_monthly_revenue():
    orders, customers = fresh()
    result = p.task_10(orders, customers)
    actual = dict(zip(result["month"], result["revenue"]))
    assert actual == {"2026-01": 370, "2026-02": 1350}


def test_11_normalize_statuses_without_mutation():
    orders, customers = fresh()
    orders.loc[0, "status"] = " PAID "
    result = p.task_11(orders, customers)
    assert result.loc[0, "status"] == "paid"
    assert orders.loc[0, "status"] == " PAID "


def test_12_top_customer():
    orders, customers = fresh()
    result = p.task_12(orders, customers)
    assert len(result) == 1
    assert result.iloc[0]["customer_name"] == "Oleh"
    assert result.iloc[0]["revenue"] == 700


def test_13_quality_report():
    orders, customers = fresh()
    assert p.task_13(orders, customers) == {
        "total_rows": 8, "missing_amount": 1,
        "non_positive_amount": 1, "duplicate_order_id": 0,
    }


def test_14_validate_schema():
    orders, customers = fresh()
    assert p.task_14(orders, customers) == []


def test_15_merge_integrity():
    orders, customers = fresh()
    assert p.task_15(orders, customers) is True
    duplicated = pd.concat([customers, customers.iloc[[0]]], ignore_index=True)
    assert p.task_15(orders, duplicated) is False
