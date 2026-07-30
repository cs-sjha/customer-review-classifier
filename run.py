import argparse
import logging
import sys

import uvicorn

from app.analytics import summarize
from app.classifier import classify_review
from app.config import CLASSIFIED_OUTPUT, DATA_PATH, OUTPUT_DIR, SUMMARY_OUTPUT, API_HOST, API_PORT
from app.loader import load_reviews
from app.spam_detector import detect_spam
from app.utils import ensure_output_dirs, write_json

logger = logging.getLogger(__name__)


def run_batch():
    ensure_output_dirs(OUTPUT_DIR)
    df = load_reviews(DATA_PATH)

    df["Sentiment"] = df["review"].apply(classify_review)
    df["Spam"] = df["review"].apply(detect_spam)

    df.to_csv(CLASSIFIED_OUTPUT, index=False)

    summary = summarize(df)
    write_json(SUMMARY_OUTPUT, summary)

    logger.info("Saved classified reviews to %s", CLASSIFIED_OUTPUT)
    logger.info("Saved summary to %s", SUMMARY_OUTPUT)


def serve():
    uvicorn.run("api.main:app", host=API_HOST, port=API_PORT, log_level="info")


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--serve", action="store_true", help="Run API server")
    args = parser.parse_args(argv)

    if args.serve:
        serve()
    else:
        try:
            run_batch()
        except Exception:
            logger.exception("Batch run failed")
            sys.exit(1)


if __name__ == "__main__":
    main()
