import streamlit as st
import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_option('client.showErrorDetails', False)

st.set_page_config(page_title="Electricity Forecast", layout="wide")

st.title("⚡ Electricity Demand Forecasting System")

st.markdown("Predict electricity usage and identify peak demand hours.")

st.divider()

# -------------------------
# INPUT SECTION
# -------------------------

st.subheader("Enter Current Electricity Features")

col1, col2, col3 = st.columns(3)

with col1:
    hour = st.slider("Hour of Day", 0, 23, 18)

with col2:
    lag_1 = st.number_input("Previous Hour Power (lag_1)", value=1.5)
    lag_24 = st.number_input("Same Hour Yesterday (lag_24)", value=1.4)

with col3:
    lag_168 = st.number_input("Same Hour Last Week (lag_168)", value=1.6)

st.divider()

st.subheader("Rolling Statistics")

col4, col5, col6 = st.columns(3)

with col4:
    rolling_mean_3 = st.number_input("Rolling Mean 3 Hours", value=1.5)

with col5:
    rolling_mean_24 = st.number_input("Rolling Mean 24 Hours", value=1.4)

with col6:
    rolling_mean_168 = st.number_input("Rolling Mean 168 Hours", value=1.4)

# -------------------------
# CYCLICAL ENCODING
# -------------------------

hour_sin = np.sin(2 * np.pi * hour / 24)
hour_cos = np.cos(2 * np.pi * hour / 24)

data = {
    "hour": hour,
    "hour_sin": hour_sin,
    "hour_cos": hour_cos,
    "day": 27,
    "day_of_week": 5,
    "month": 11,
    "is_weekend": 1,
    "lag_1": lag_1,
    "lag_24": lag_24,
    "lag_168": lag_168,
    "rolling_mean_3": rolling_mean_3,
    "rolling_mean_24": rolling_mean_24,
    "rolling_mean_168": rolling_mean_168
}

st.divider()

# -------------------------
# NEXT HOUR PREDICTION
# -------------------------

if st.button("🔮 Predict Next Hour"):

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=data
    )

    prediction = response.json()["predicted_power"]

    st.success(f"Predicted Power Consumption: **{prediction:.2f} kW**")

# -------------------------
# 24 HOUR FORECAST
# -------------------------

if st.button("📈 Forecast Next 24 Hours"):

    response = requests.post(
        "http://127.0.0.1:8000/forecast24",
        json=data
    )

    forecast = response.json()["forecast_24_hours"]

    df = pd.DataFrame({
        "Hour": range(1, 25),
        "Power": forecast
    })

    st.subheader("24 Hour Electricity Forecast")

    # Forecast graph
    fig, ax = plt.subplots(figsize=(10,5))

    ax.plot(df["Hour"], df["Power"], linewidth=3)
    ax.set_title("Electricity Demand Forecast")
    ax.set_xlabel("Hours Ahead")
    ax.set_ylabel("Power Consumption (kW)")
    ax.grid(True)

    st.pyplot(fig)

    # -------------------------
    # PEAK USAGE DETECTION
    # -------------------------

    peak_hour = df.loc[df["Power"].idxmax()]

    st.subheader("Peak Demand Insight")

    colA, colB, colC = st.columns(3)

    with colA:
        st.metric(
            label="Peak Hour",
            value=f"{int(peak_hour['Hour'])}"
        )

    with colB:
        st.metric(
            label="Peak Power",
            value=f"{peak_hour['Power']:.2f} kW"
        )

    with colC:
        st.metric(
            label="Average Forecast",
            value=f"{df['Power'].mean():.2f} kW"
        )

    # -------------------------
    # ALERT SYSTEM
    # -------------------------

    st.subheader("⚠ Electricity Alerts")

    threshold = df["Power"].mean() * 1.3

    alerts = df[df["Power"] > threshold]

    if len(alerts) > 0:
        st.warning("High electricity usage expected")

        st.dataframe(alerts)

    else:
        st.success("No high-usage alerts detected")

    st.divider()

# -------------------------
# HISTORICAL TREND (DEMO)
# -------------------------

st.subheader("Historical Usage Trend (Sample)")

# Dummy example trend (for visualization)
hours = np.arange(0, 48)
usage = np.sin(hours / 5) + np.random.normal(0, 0.1, 48) + 2

history_df = pd.DataFrame({
    "Hour": hours,
    "Power": usage
})

fig2, ax2 = plt.subplots()

ax2.plot(history_df["Hour"], history_df["Power"])
ax2.set_title("Recent Electricity Consumption Trend")
ax2.set_xlabel("Hour")
ax2.set_ylabel("Power (kW)")
ax2.grid(True)

st.pyplot(fig2)

st.divider()

st.caption("AI Powered Electricity Forecasting Dashboard")