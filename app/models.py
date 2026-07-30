from pydantic import BaseModel


class ReviewPrediction(BaseModel):
    review: str
    sentiment: str
    spam: bool
