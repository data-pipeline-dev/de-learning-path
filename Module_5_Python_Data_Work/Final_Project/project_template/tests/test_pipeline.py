"""Власні тести для Python Data Preparation Pipeline."""

import pytest


def test_accepted_and_rejected_counts():
    # TODO: Перевір 12 прийнятих і 6 відхилених замовлень.
    pytest.fail("TODO: реалізуй перевірку кількості записів")


def test_api_deduplication():
    # TODO: Перевір, що повтори API не дублюють замовлення.
    pytest.fail("TODO: реалізуй перевірку дедуплікації")


def test_amount_reconciliation():
    # TODO: Перевір контрольну суму прийнятих замовлень.
    pytest.fail("TODO: реалізуй звірку суми")
