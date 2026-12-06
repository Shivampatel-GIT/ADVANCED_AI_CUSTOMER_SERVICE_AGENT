
from agent.priority_classifier import detect_priority

from services.ticket_service import create_ticket


def handle_escalation(
    customer_id,
    message,
    order_id=None,
    category="GENERAL"
):

    priority = detect_priority(message)

    # Determine whether human intervention is required
    escalation_required = priority in [
        "HIGH",
        "CRITICAL"
    ]

    result = create_ticket(
        customer_id=customer_id,
        description=message,
        category=category,
        order_id=order_id,
        priority=priority
    )

    if not result["success"]:
        return result

    return {
        "success": True,
        "ticket_id": result["ticket_id"],
        "priority": priority,
        "escalated": escalation_required,
        "response": (
            "Your complaint has been registered. "
            "Our support team will review it."
            if not escalation_required
            else
            "Your complaint has been registered "
            "with high priority and flagged for "
            "human support review."
        )
    }
