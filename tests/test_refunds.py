
from services.refund_service import check_refund_eligibility


def test_refund_for_damaged_delivered_order():

    result = check_refund_eligibility(
        "ORD1001",
        "C101"
    )

    assert result["eligible"] is True


def test_refund_for_invalid_order():

    result = check_refund_eligibility(
        "INVALID",
        "C101"
    )

    assert result["eligible"] is False
