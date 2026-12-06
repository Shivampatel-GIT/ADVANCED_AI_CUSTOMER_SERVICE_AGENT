
from agent.sentiment_analyzer import analyze_sentiment


def detect_priority(message):

    text = message.lower()

    critical_keywords = [
        "fraud", "account hacked",
        "unauthorized payment", "data stolen"
    ]

    high_keywords = [
        "damaged", "broken",
        "urgent", "immediate",
        "not resolved"
    ]

    for word in critical_keywords:
        if word in text:
            return "CRITICAL"

    for word in high_keywords:
        if word in text:
            return "HIGH"

    sentiment = analyze_sentiment(message)

    if sentiment["sentiment"] == "NEGATIVE":
        return "MEDIUM"

    return "LOW"
