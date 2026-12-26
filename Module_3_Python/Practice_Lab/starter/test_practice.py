from datetime import datetime
from decimal import Decimal
import pytest
import practice as p


def test_01_add_numbers():
    assert p.add_numbers(2, 3) == 5
    assert p.add_numbers(-4, 9) == 5
    assert p.add_numbers(1.5, 2.25) == pytest.approx(3.75)


def test_02_normalize_name():
    assert p.normalize_name("  aNNa   ivANOVA ") == "Anna Ivanova"
    assert p.normalize_name("oleh") == "Oleh"
    assert p.normalize_name("") == ""


def test_03_order_total():
    assert p.order_total(100, 2, 10) == pytest.approx(180)
    assert p.order_total(49.5, 2, 0) == pytest.approx(99)
    assert p.order_total(200, 1, 25) == pytest.approx(150)


@pytest.mark.parametrize(("amount", "expected"), [
    (0, "small"), (500, "small"), (501, "medium"),
    (1500, "medium"), (1500.01, "large"),
])
def test_04_classify_amount(amount, expected):
    assert p.classify_amount(amount) == expected


def test_05_count_valid_amounts():
    assert p.count_valid_amounts([10, 0, -2, 5, 1.5]) == 3
    assert p.count_valid_amounts([]) == 0


def test_06_sum_positive():
    assert p.sum_positive([10, 0, -2, 5]) == 15
    assert p.sum_positive([-1, 0]) == 0


def test_07_max_order_amount():
    assert p.max_order_amount([10, 40, 20]) == 40
    assert p.max_order_amount([]) is None


def test_08_unique_customers():
    rows = [{"customer_id": "C1"}, {"customer_id": "C2"}, {"customer_id": "C1"}]
    assert p.unique_customers(rows) == 2


def test_09_count_statuses():
    rows = [{"status": "paid"}, {"status": "pending"}, {"status": "paid"}]
    assert p.count_statuses(rows) == {"paid": 2, "pending": 1}


def test_10_paid_orders_does_not_mutate_input():
    rows = [{"order_id": 1, "status": "paid"}, {"order_id": 2, "status": "pending"}]
    original = [row.copy() for row in rows]
    result = p.paid_orders(rows)
    assert result == [rows[0]]
    assert result is not rows
    assert rows == original


def test_11_average_amount():
    assert p.average_amount([{"amount": 10}, {"amount": 20}]) == 15
    assert p.average_amount([]) == 0


def test_12_safe_divide():
    assert p.safe_divide(9, 3) == 3
    assert p.safe_divide(1, 0) is None


def test_13_format_date():
    assert p.format_date("2026-12-05") == "05.12.2026"
    assert p.format_date("2026-02-30") is None
    assert p.format_date("not-a-date") is None


def test_14_is_valid_order():
    assert p.is_valid_order({"order_id": 1, "customer_id": "C1", "amount": 10})
    assert not p.is_valid_order({"order_id": 0, "customer_id": "C1", "amount": 10})
    assert not p.is_valid_order({"order_id": True, "customer_id": "C1", "amount": 10})
    assert not p.is_valid_order({"order_id": 1, "customer_id": " ", "amount": 10})
    assert not p.is_valid_order({"order_id": 1, "customer_id": "C1", "amount": 0})


def test_15_sales_by_customer():
    rows = [{"customer_id": "C1", "amount": 10}, {"customer_id": "C2", "amount": 5},
            {"customer_id": "C1", "amount": 7}]
    assert p.sales_by_customer(rows) == {"C1": 17, "C2": 5}


def test_16_deduplicate_orders_preserves_first_and_order():
    rows = [{"order_id": 1, "v": "first"}, {"order_id": 2}, {"order_id": 1, "v": "second"}]
    assert p.deduplicate_orders(rows) == [rows[0], rows[1]]
    assert rows[2]["v"] == "second"


def test_17_enrich_orders_does_not_mutate_inputs():
    orders = [{"order_id": 1, "customer_id": "C1"}, {"order_id": 2, "customer_id": "CX"}]
    customers = [{"customer_id": "C1", "customer_name": "Anna"}]
    result = p.enrich_orders(orders, customers)
    assert result == [
        {"order_id": 1, "customer_id": "C1", "customer_name": "Anna"},
        {"order_id": 2, "customer_id": "CX", "customer_name": None},
    ]
    assert "customer_name" not in orders[0]


def test_18_chunk_list():
    assert p.chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert p.chunk_list([], 3) == []


def test_19_top_customer_tie_break():
    rows = [{"customer_id": "C2", "amount": 10}, {"customer_id": "C1", "amount": 10}]
    assert p.top_customer(rows) == "C1"
    assert p.top_customer([]) is None


def test_20_moving_average():
    assert p.moving_average([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]
    assert p.moving_average([1, 2], 3) == []


def test_21_latest_order_status():
    events = [
        {"order_id": 1, "changed_at": "2026-01-01 10:00:00", "status": "new"},
        {"order_id": 2, "changed_at": "2026-01-01 11:00:00", "status": "paid"},
        {"order_id": 1, "changed_at": "2026-01-02 09:00:00", "status": "shipped"},
    ]
    result = p.latest_order_status(events)
    if isinstance(result, dict):
        actual = {key: (value["status"] if isinstance(value, dict) else value) for key, value in result.items()}
    else:
        actual = {row["order_id"]: row["status"] for row in result}
    assert actual == {1: "shipped", 2: "paid"}


def test_22_validate_columns():
    assert p.validate_columns(["id", "amount", "id"], ["id", "date", "amount", "status"]) == ["date", "status"]


def test_23_quality_report():
    rows = [
        {"order_id": 1, "customer_id": "C1", "amount": 10},
        {"order_id": 1, "customer_id": "", "amount": "bad"},
        {"order_id": 2, "customer_id": "C2", "amount": 0},
    ]
    assert p.quality_report(rows) == {
        "total_rows": 3, "missing_customer_id": 1,
        "invalid_amount": 2, "duplicate_order_id": 1,
    }


def test_24_monthly_sales():
    rows = [
        {"order_date": "2026-01-01", "amount": 10},
        {"order_date": "2026-01-15", "amount": 5},
        {"order_date": "2026-02-01", "amount": 7},
    ]
    assert p.monthly_sales(rows) == {"2026-01": 15, "2026-02": 7}


def test_25_first_unique_char():
    assert p.first_unique_char("swiss") == "w"
    assert p.first_unique_char("aabb") is None
    assert p.first_unique_char("aA") == "a"


def test_26_two_sum_indices():
    result = p.two_sum_indices([2, 7, 11, 15], 9)
    assert result in ([0, 1], (0, 1))


def test_27_rotate_right():
    assert p.rotate_right([1, 2, 3, 4], 1) == [4, 1, 2, 3]
    assert p.rotate_right([1, 2, 3], 4) == [3, 1, 2]
    assert p.rotate_right([], 3) == []


def test_28_flatten_once():
    assert p.flatten_once([[1, 2], [3], 4, [[5]]]) == [1, 2, 3, 4, [5]]


def test_29_top_n_customers():
    rows = [{"customer_id": "C2", "amount": 10}, {"customer_id": "C1", "amount": 10},
            {"customer_id": "C3", "amount": 5}]
    assert p.top_n_customers(rows, 2) == ["C1", "C2"]


def test_30_merge_sorted_lists():
    assert p.merge_sorted_lists([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    assert p.merge_sorted_lists([], [1, 2]) == [1, 2]


def test_31_is_palindrome():
    assert p.is_palindrome("Never odd or even")
    assert not p.is_palindrome("Data Engineer")


def test_32_count_words():
    assert p.count_words("Data data ENGINEER") == {"data": 2, "engineer": 1}


def test_33_parse_amount():
    assert p.parse_amount(" 12.50 ") == Decimal("12.50")
    assert p.parse_amount("12,50") is None


def test_34_missing_ids():
    assert p.missing_ids([1, 2, 5], 1, 6) == [3, 4, 6]


def test_35_running_total():
    assert p.running_total([2, -1, 4]) == [2, 1, 5]


def test_36_group_ids_by_status():
    rows = [{"order_id": 1, "status": "paid"}, {"order_id": 2, "status": "new"},
            {"order_id": 3, "status": "paid"}]
    assert p.group_ids_by_status(rows) == {"paid": [1, 3], "new": [2]}


def test_37_calculate_balance():
    events = [{"type": "credit", "amount": 10}, {"type": "debit", "amount": 3}]
    assert p.calculate_balance(events, 100) == 107


def test_38_split_valid_orders():
    rows = [{"order_id": 1, "amount": 10}, {"order_id": 0, "amount": 5},
            {"order_id": 2, "amount": -1}]
    accepted, rejected = p.split_valid_orders(rows)
    assert accepted == [rows[0]]
    assert rejected == rows[1:]


def test_39_most_frequent_tie_break():
    assert p.most_frequent([3, 2, 3, 2, 1]) == 2


def test_40_make_batches():
    assert p.make_batches([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]


def test_41_reconcile_counts():
    assert p.reconcile_counts(10, 7, 3) is True
    assert p.reconcile_counts(10, 7, 2) is False


def test_42_safe_int():
    assert p.safe_int(" 42 ") == 42
    assert p.safe_int("4.2") is None


def test_43_extract_email_domain():
    assert p.extract_email_domain("User@Example.COM") == "example.com"
    assert p.extract_email_domain("user@@example.com") is None
    assert p.extract_email_domain("user@") is None


def test_44_median_valid_amount():
    rows = [{"amount": 10}, {"amount": 30}, {"amount": -1}, {"amount": None}]
    assert p.median_valid_amount(rows) == 20
    assert p.median_valid_amount([{"amount": 0}]) is None
