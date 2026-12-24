# Heart Disease Prediction API

## Project Overview
This project is a Machine Learning-based Heart Disease Prediction API built using FastAPI. It predicts the presence or absence of heart disease using patient health-related input features.

## Technologies Used
- Python
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Docker
- Docker Compose
- Render

## Project Structure
```text
heart-disease-api/
├── app/
│   ├── main.py
│   └── schemas.py
├── model/
│   └── heart_model.joblib
├── data/
│   └── heart.csv
├── train_model.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Installation and Local Setup

Clone the repository:

```bash
git clone https://github.com/Bithi1707/heart-disease-api.git
cd heart-disease-api
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run with Docker

Build Docker image:

```bash
docker compose build
```

Run the application:

```bash
docker compose up
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Health check |
| GET | /info | Model information |
| POST | /predict | Heart disease prediction |

## Live Deployment

**Live API:**  
[Click Here to Open Live API](https://heart-disease-api-88vv.onrender.com)

**Swagger UI (API Documentation):**  
[Click Here to Open Swagger UI](https://heart-disease-api-88vv.onrender.com/docs)

**Health Check:**  
[Check API Health](https://heart-disease-api-88vv.onrender.com/health)

**Model Information:**  
[View Model Information](https://heart-disease-api-88vv.onrender.com/info)

## Testing Results

- Health endpoint: Successful
- Info endpoint: Successful
- Prediction endpoint: Successful

## Deployment Platform

Render (Docker-based Web Service)

**Note:** This project is developed for educational purposes only and is not intended for medical diagnosis.
