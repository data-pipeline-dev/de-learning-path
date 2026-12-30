"""Власні тести для validator.py."""

import pytest
from validator import validate_order, total_amount


def test_valid_order():
    # TODO: Підготуй коректний запис і перевір результат validate_order.
    pytest.fail("TODO: реалізуй перевірку коректного запису")


def test_invalid_orders():
    # TODO: Перевір нечислову та нульову суму, невідомий статус і порожній customer_id.
    pytest.fail("TODO: реалізуй негативні перевірки")


def test_total_amount():
    # TODO: Перевір total_amount для значень 100, 200, 300.
    pytest.fail("TODO: реалізуй перевірку суми")
