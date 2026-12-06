
from typing import TypedDict, Optional
from langgraph.graph import StateGraph, END

from agent.intent_classifier import detect_intent
from services.order_service import get_order
from services.refund_service import check_refund_eligibility
from services.escalation_service import handle_escalation
from knowledge_base.answer_engine import answer_policy_question


class AgentState(TypedDict):
    message: str
    customer_id: str
    order_id: Optional[str]
    intent: str
    response: str


def classify_node(state: AgentState):

    intent = detect_intent(state["message"])

    return {"intent": intent}


def order_node(state: AgentState):

    order_id = state.get("order_id")

    if not order_id:
        return {"response": "Please provide your order ID."}

    order = get_order(order_id, state["customer_id"])

    if not order:
        return {"response": "Order not found."}

    return {
        "response": f"Your order status is {order['status']}."
    }


def refund_node(state: AgentState):

    order_id = state.get("order_id")

    if not order_id:
        return {"response": "Please provide your order ID."}

    result = check_refund_eligibility(
        order_id, state["customer_id"]
    )

    if result["eligible"]:
        return {
            "response": "Your order is eligible for a refund review. Please submit the request through Refund Management."
        }

    return {"response": result["message"]}


def complaint_node(state: AgentState):

    result = handle_escalation(
        customer_id=state["customer_id"],
        message=state["message"],
        order_id=state.get("order_id"),
        category="COMPLAINT"
    )

    return {"response": result.get("response", result.get("message"))}


def policy_node(state: AgentState):

    result = answer_policy_question(state["message"])

    return {"response": result["response"]}


def general_node(state: AgentState):

    return {
        "response": "I can help with orders, refunds, complaints and policies."
    }


def route_intent(state: AgentState):

    routes = {
        "ORDER_TRACKING": "order",
        "REFUND_REQUEST": "refund",
        "COMPLAINT": "complaint",
        "POLICY_QUERY": "policy"
    }

    return routes.get(state["intent"], "general")


graph = StateGraph(AgentState)

graph.add_node("classify", classify_node)
graph.add_node("order", order_node)
graph.add_node("refund", refund_node)
graph.add_node("complaint", complaint_node)
graph.add_node("policy", policy_node)
graph.add_node("general", general_node)

graph.set_entry_point("classify")

graph.add_conditional_edges(
    "classify",
    route_intent,
    {
        "order": "order",
        "refund": "refund",
        "complaint": "complaint",
        "policy": "policy",
        "general": "general"
    }
)

for node in ["order", "refund", "complaint", "policy", "general"]:
    graph.add_edge(node, END)

customer_support_graph = graph.compile()


def run_agent(message, customer_id, order_id=None):

    return customer_support_graph.invoke({
        "message": message,
        "customer_id": customer_id,
        "order_id": order_id,
        "intent": "",
        "response": ""
    })
