
import re


INTENTS = {
    "REFUND_REQUEST": [
        "refund", "money back", "return my money",
        "want my money", "damaged"
    ],

    "ORDER_TRACKING": [
        "track", "where is my order",
        "order status", "delivery status"
    ],

    "COMPLAINT": [
        "complaint", "bad service",
        "poor service", "not satisfied"
    ],

    "GREETING": [
        "hello", "hi", "hey", "good morning"
    ]
}


def detect_intent(message):

    message = re.sub(
        r"[^a-z0-9\s]",
        " ",
        message.lower()
    )

    for intent, keywords in INTENTS.items():

        for keyword in keywords:

            if keyword in message:
                return intent

    return "GENERAL_QUERY"

