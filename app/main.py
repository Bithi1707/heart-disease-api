
from fastapi import FastAPI
import pandas as pd
import joblib

from pathlib import Path
from app.schemas import HeartDiseaseInput


# 1. Initialize FastAPI

app = FastAPI(
    title="Heart Disease Prediction API",
    description="API for predicting heart disease using Machine Learning",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Heart Disease Prediction API is running!",
        "status": "success",
        "documentation": "/docs",
        "health": "/health",
        "model_info": "/info"
    }
# 2. Load the trained model

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "heart_model.joblib"

model = joblib.load(MODEL_PATH)


# 3. Define feature names

FEATURES = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
    "ca",
    "thal"
]


# 4. Health endpoint

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "message": "Heart Disease API is running"
    }


# 5. Info endpoint

@app.get("/info")
def model_info():

    return {
        "model_type": "Random Forest Classifier",
        "features": FEATURES,
        "total_features": len(FEATURES),
        "target": "Heart Disease"
    }


# 6. Prediction endpoint

@app.post("/predict")
def predict_heart_disease(data: HeartDiseaseInput):

    input_data = pd.DataFrame(
        [data.model_dump()],
        columns=FEATURES
    )

    prediction = model.predict(input_data)[0]

    return {
        "heart_disease": bool(prediction)
    }
