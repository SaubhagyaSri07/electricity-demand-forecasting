from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import numpy as np
import joblib

app = FastAPI()

# ENABLE CORS (for React)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# LOAD MODEL

model = joblib.load("models/electricity_forecast_model_v2.pkl")
features = joblib.load("models/model_features.pkl")


@app.get("/")
def home():
    return {"message": "Electricity Forecasting API running"}

# PREDICT NEXT HOUR

@app.post("/predict")
def predict(data: dict):

    df = pd.DataFrame([data]).astype(float)

    prediction = model.predict(df[features])

    return {
        "predicted_power": float(prediction[0])
    }

# 24 HOUR FORECAST

@app.post("/forecast24")
def forecast_24(data: dict):

    df = pd.DataFrame([data]).astype(float)

    predictions = []
    current_row = df.copy()

    for i in range(24):

        pred = model.predict(current_row[features])[0]

        predictions.append(float(pred))

        # update lag features
        current_row["lag_168"] = current_row["lag_24"]
        current_row["lag_24"] = current_row["lag_1"]
        current_row["lag_1"] = pred

        # update rolling features
        current_row["rolling_mean_3"] = (
            current_row["lag_1"]
            + current_row["lag_24"]
            + current_row["lag_168"]
        ) / 3

    # peak detection
    peak_value = max(predictions)
    peak_hour = predictions.index(peak_value) + 1

    return {
        "forecast_24_hours": predictions,
        "peak_hour": peak_hour,
        "peak_power": float(peak_value),
        "average_power": float(np.mean(predictions))
    }

# API STATUS

@app.get("/summary")
def summary():
    return {"status": "API running successfully"}