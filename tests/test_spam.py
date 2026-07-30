from app.spam_detector import detect_spam


def test_spam_detection():
    assert detect_spam("Buy now") is True
    assert detect_spam("Amazing phone") is False
