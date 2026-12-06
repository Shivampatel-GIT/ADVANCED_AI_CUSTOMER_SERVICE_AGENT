
from database.seed import seed_database

from services.customer_service import get_customer
from services.order_service import track_order
from services.refund_service import check_refund_eligibility


seed_database()

customer = get_customer("C101")
print("CUSTOMER:", customer)

order = track_order("ORD1001", "C101")
print("ORDER:", order)

refund = check_refund_eligibility(
    "ORD1001", "C101"
)
print("REFUND:", refund)
