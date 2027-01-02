from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest

from billing.refunds import refund
from jobs.dispute_sync import sync_lost_disputes


def make_charge(amount="100.00", refunded="0"):
    return SimpleNamespace(
        id="ch_1",
        account_id="acct_1",
        amount=Decimal(amount),
        refunded=Decimal(refunded),
    )


@pytest.mark.parametrize("amount", [Decimal("0"), Decimal("-5")])
def test_refund_rejects_non_positive_amount(amount):
    charge = make_charge()
    with patch("billing.refunds.post_entry") as post_entry:
        with pytest.raises(ValueError):
            refund(charge, amount)
    post_entry.assert_not_called()
    assert charge.refunded == 0


def test_refund_posts_credit_and_bumps_refunded():
    charge = make_charge()
    with patch("billing.refunds.post_entry") as post_entry:
        refund(charge, Decimal("40.00"))
    post_entry.assert_called_once_with("acct_1", Decimal("-40.00"), memo="refund ch_1")
    assert charge.refunded == Decimal("40.00")


def test_dispute_sync_refunds_each_lost_dispute():
    charge = make_charge()
    processor = MagicMock()
    processor.lost_disputes.return_value = [
        SimpleNamespace(charge_id="ch_1", amount=Decimal("25.00"))
    ]
    with patch("jobs.dispute_sync.get_charge", return_value=charge), patch(
        "billing.refunds.post_entry"
    ):
        sync_lost_disputes(processor)
    assert charge.refunded == Decimal("25.00")
