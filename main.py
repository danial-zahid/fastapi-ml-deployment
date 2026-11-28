from pathlib import Path
import joblib
from fastapi import FastAPI
from pydantic import BaseModel


class PredictionRequest(BaseModel):
    feature_1: float
    feature_2: float


class PredictionResponse(BaseModel):
    prediction: float


app = FastAPI(title="MLOps FastAPI Demo")

model_path = Path(__file__).with_name("model.joblib")
model = joblib.load(model_path)


@app.get("/")
def root():
    return {"status": "running", "docs": "/docs"}


@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    features = [[request.feature_1, request.feature_2]]
    prediction = float(model.predict(features)[0])
    return PredictionResponse(prediction=prediction)
