import threading
from typing import Optional

from transformers import pipeline

from app.config import SENTIMENT_THRESHOLD


class _Classifier:
    """Lazy-loading wrapper around a transformers pipeline."""

    def __init__(self):
        self._lock = threading.Lock()
        self._pipe: Optional[callable] = None

    def _load(self):
        # expensive to construct; do it once
        self._pipe = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english",
        )

    def predict(self, text: str):
        if self._pipe is None:
            with self._lock:
                if self._pipe is None:
                    self._load()

        return self._pipe(text)[0]


_classifier = _Classifier()


def classify_review(review: str) -> str:
    result = _classifier.predict(review)
    label = result["label"]
    score = result["score"]

    if score < SENTIMENT_THRESHOLD:
        return "Neutral"

    return "Positive" if label == "POSITIVE" else "Negative"
