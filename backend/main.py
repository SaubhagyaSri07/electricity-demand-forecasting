from fastapi import FastAPI
import pandas as pd
import numpy as np
import joblib

app = FastAPI()

# Load model and features
model = joblib.load("models/electricity_forecast_model_v2.pkl")
features = joblib.load("models/model_features.pkl")


@app.get("/")
def home():
    return {"message": "Electricity Forecasting API running"}


# Predict next hour
@app.post("/predict")
def predict(data: dict):

    df = pd.DataFrame([data])

    prediction = model.predict(df[features])

    return {
        "predicted_power": float(prediction[0])
    }


# NEW: 24-hour forecasting endpoint
@app.post("/forecast24")
def forecast_24(data: dict):

    df = pd.DataFrame([data])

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
            current_row["lag_1"] + current_row["lag_24"] + current_row["lag_168"]
        ) / 3

    return {
        "forecast_24_hours": predictions
    }


@app.get("/summary")
def summary():
    return {"status": "API running successfully"}