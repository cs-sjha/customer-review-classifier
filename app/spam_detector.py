SPAM_WORDS = [
    "buy now",
    "click here",
    "offer",
    "discount",
    "visit",
    "subscribe",
    "win",
    "free",
    "cash",
    "limited offer",
]


def detect_spam(review):
    review = review.lower()
    return any(word in review for word in SPAM_WORDS)
