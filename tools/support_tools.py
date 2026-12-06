
from services.order_service import track_order
from services.refund_service import (
    check_refund_eligibility,
    submit_refund
)


def order_tracking_tool(order_id, customer_id):

    return track_order(order_id, customer_id)


def refund_check_tool(order_id, customer_id):

    return check_refund_eligibility(
        order_id, customer_id
    )


def refund_submission_tool(
    order_id, customer_id, reason
):

    return submit_refund(
        order_id,
        customer_id,
        reason
    )
