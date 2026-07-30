# Customer Review Intelligence Platform

This project builds a simple customer review classification pipeline using DistilBERT for sentiment analysis and basic spam detection.

## Structure

- app/: core logic for loading, classifying, detecting spam, analytics, and configuration
- api/: FastAPI prediction endpoint
- data/: sample review dataset
- output/: generated CSV and JSON outputs
- tests/: unit tests for core functionality

## Run locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the pipeline:
   ```bash
   python run.py
   ```
3. Start the API:
   ```bash
   uvicorn api.main:app --reload
   ```

## Run tests

```bash
pytest
```
