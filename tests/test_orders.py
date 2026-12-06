
from services.order_service import get_order


def test_valid_order():

    result = get_order("ORD1001", "C101")

    assert result is not None


def test_invalid_customer_order():

    result = get_order("ORD1001", "WRONG_CUSTOMER")

    assert result is None
