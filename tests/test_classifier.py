from app.classifier import classify_review


def test_classify_review_returns_known_label():
    result = classify_review("This phone is amazing")
    assert result in {"Positive", "Negative", "Neutral"}
