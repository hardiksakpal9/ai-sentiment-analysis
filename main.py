from fastapi import FastAPI
from pydantic import BaseModel
from model import analyze_sentiment

app = FastAPI()

class ReviewRequest(BaseModel):
    text: str

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/predict")
def predict_sentiment(request: ReviewRequest):
    result = analyze_sentiment(request.text)
    return result
