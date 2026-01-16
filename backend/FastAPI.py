from fastapi import FastAPI, Query
import httpx
import os
import joblib
import numpy as np

# --- Load API keys from environment variables ---
AIRVISUAL_API_KEY = os.getenv("AIRVISUAL_API_KEY", "7a58400d-9bd4-4b19-b96c-c9c755700697")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "6f099d049fd1768c9e078ff405cdcfc7")
OPENAQ_KEY = os.getenv("OPENAQ_KEY", "YOUR_REAL_OPENAQ_KEY")
AIRNOW_API_KEY = os.getenv("AIRNOW_API_KEY", "73C28CFA-AE23-4BCB-8A19-B2F63161FADC")

# --- Load trained model once at startup ---
model = joblib.load("backend/models/asthma_rf_model.pkl")

app = FastAPI(title="Asthma Environmental Risk API")

@app.get("/")
def root():
    return {"message": "Asthma Environmental Risk API is running"}

# --- Core environmental data retrieval ---
@app.get("/airquality")
async def get_air_quality(lat: float = Query(...), lon: float = Query(...)):
    # AirVisual AQI
    airvisual_url = f"https://api.airvisual.com/v2/nearest_city?lat={lat}&lon={lon}&key={AIRVISUAL_API_KEY}"
    async with httpx.AsyncClient() as client:
        r = await client.get(airvisual_url)
        airvisual_data = r.json()
    pollution = airvisual_data["data"]["current"]["pollution"]
    aqius = pollution["aqius"]
    mainus = pollution["mainus"]

    # OpenWeather
    weather_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"lat": lat, "lon": lon, "appid": OPENWEATHER_API_KEY, "units": "metric"}
    async with httpx.AsyncClient() as client:
        r = await client.get(weather_url, params=params)
        weather_data = r.json()
    temperature = weather_data["main"]["temp"]
    humidity = weather_data["main"]["humidity"]
    wind_speed = weather_data["wind"]["speed"]

    return {
        "city": airvisual_data["data"]["city"],
        "state": airvisual_data["data"]["state"],
        "country": airvisual_data["data"]["country"],
        "aqius": aqius,
        "main_pollutant": mainus,
        "temperature": temperature,
        "humidity": humidity,
        "wind_speed": wind_speed
    }

# --- ML Risk Prediction Endpoint ---
@app.get("/predict")
async def predict_asthma_risk(lat: float = Query(...), lon: float = Query(...)):
    # Get environmental data
    env = await get_air_quality(lat, lon)

    # Build feature vector for ML model
    features = np.array([[env["aqius"], env["temperature"], env["humidity"], env["wind_speed"]]])
    
    # Predict risk (0-1)
    risk_score = model.predict_proba(features)[0][1]  # assuming binary classifier: 0=Low,1=High

    # Map risk_score to recommendation
    if risk_score < 0.33:
        recommendation = "Low risk: Enjoy outdoor activities"
    elif risk_score < 0.66:
        recommendation = "Moderate risk: Consider wearing a mask outdoors"
    else:
        recommendation = "High risk: Limit outdoor exposure, wear N95 mask"

    return {
        "city": env["city"],
        "state": env["state"],
        "country": env["country"],
        "environmental_data": env,
        "risk_score": round(risk_score, 2),
        "recommendation": recommendation
    }
