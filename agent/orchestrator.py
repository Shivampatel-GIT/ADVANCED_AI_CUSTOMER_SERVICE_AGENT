
from services.escalation_service import handle_escalation
from knowledge_base.answer_engine import answer_policy_question
from agent.intent_classifier import detect_intent

from tools.support_tools import (
    order_tracking_tool,
    refund_check_tool,
    refund_submission_tool
)


def process_message(message, customer_id, order_id=None):

    intent = detect_intent(message)

    # Policy question using RAG
    if intent == "POLICY_QUERY":

        result = answer_policy_question(message)

        return {
            "intent": intent,
            "response": result["response"],
            "sources": result["sources"]
        }

    # 1. Greeting
    if intent == "GREETING":

        return {
            "intent": intent,
            "response": "Hello! How can I help you today?"
        }

    # 2. Order tracking
    elif intent == "ORDER_TRACKING":

        if not order_id:
            return {
                "intent": intent,
                "response": "Please provide your order ID."
            }

        result = order_tracking_tool(
            order_id, customer_id
        )

        if not result["success"]:
            return {
                "intent": intent,
                "response": result["message"]
            }

        return {
            "intent": intent,
            "response": result["message"]
        }

    # 3. Refund request
    elif intent == "REFUND_REQUEST":

        if not order_id:
            return {
                "intent": intent,
                "response": "Please provide your order ID."
            }

        eligibility = refund_check_tool(
            order_id, customer_id
        )

        if not eligibility["eligible"]:
            return {
                "intent": intent,
                "response": eligibility["reason"]
            }

        submission = refund_submission_tool(
            order_id,
            customer_id,
            reason=message
        )

        return {
            "intent": intent,
            "response": submission["message"],
            "refund_details": submission
        }

    # 4. Complaint
    
    # Complaint management
    elif intent == "COMPLAINT":

        result = handle_escalation(
            customer_id=customer_id,
            message=message,
            order_id=order_id,
            category="COMPLAINT"
        )

        if not result["success"]:
            return {
                "intent": intent,
                "response": result["message"]
            }

        return {
            "intent": intent,
            "response": result["response"],
            "ticket_id": result["ticket_id"],
            "priority": result["priority"],
            "escalated": result["escalated"]
        }


    # 5. General query
    else:

        return {
            "intent": intent,
            "response": (
                "I'm here to help with orders, "
                "refunds and customer complaints. "
                "Could you explain your issue?"
            )
        }
