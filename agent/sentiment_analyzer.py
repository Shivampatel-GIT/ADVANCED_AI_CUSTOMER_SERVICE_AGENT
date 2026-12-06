
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()


def analyze_sentiment(message):

    scores = analyzer.polarity_scores(message)

    compound = scores["compound"]

    if compound >= 0.05:
        sentiment = "POSITIVE"

    elif compound <= -0.05:
        sentiment = "NEGATIVE"

    else:
        sentiment = "NEUTRAL"

    return {
        "sentiment": sentiment,
        "score": compound
    }
