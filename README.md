
# Heart Disease Prediction API

A Machine Learning based Heart Disease Prediction API built using FastAPI, Scikit-learn, and Docker.

## Features
- Heart Disease Prediction
- FastAPI REST API
- Health Check Endpoint
- Model Information Endpoint
- Dockerized Application

## Technologies
- Python 3.12
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Docker

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | API health check |
| GET | /info | Model information |
| POST | /predict | Heart disease prediction |

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run application:

```bash
uvicorn app.main:app --reload
```

Open Swagger UI:

http://localhost:8000/docs

## Run with Docker

Build:

```bash
docker compose build
```

Run:

```bash
docker compose up
```

## Model

The project uses a trained Machine Learning classifier saved with Joblib.

## Disclaimer

This project is for educational purposes only and is not intended for medical diagnosis.
