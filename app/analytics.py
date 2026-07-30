from collections import Counter


def summarize(df):
    sentiment = Counter(df["Sentiment"])

    return {
        "total_reviews": len(df),
        "positive": sentiment["Positive"],
        "negative": sentiment["Negative"],
        "neutral": sentiment["Neutral"],
        "spam": int(df["Spam"].sum()),
    }
