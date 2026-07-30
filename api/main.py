from fastapi import FastAPI, HTTPException
import logging

from app.classifier import classify_review
from app.models import ReviewPrediction
from app.spam_detector import detect_spam
from app.config import API_HOST, API_PORT

logger = logging.getLogger(__name__)

app = FastAPI(title="Customer Review Intelligence Platform")


@app.on_event("startup")
def startup_event():
    # Warm up the ML model so the first real request is fast
    try:
        classify_review("Warmup")
        logger.info("Model warmed up")
    except Exception:
        logger.exception("Model warmup failed")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=ReviewPrediction)
def predict(review: str):
    try:
        sentiment = classify_review(review)
        spam = detect_spam(review)
        return {"review": review, "sentiment": sentiment, "spam": spam}
    except Exception as exc:
        logger.exception("Prediction failed")
        raise HTTPException(status_code=500, detail=str(exc))
