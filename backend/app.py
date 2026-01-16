from fastapi import FastAPI, Query
import httpx
import os

app = FastAPI(title="Asthma Environmental Risk API")

# Load API keys from environment variables
AIRVISUAL_API_KEY = "7a58400d-9bd4-4b19-b96c-c9c755700697"
OPENWEATHER_API_KEY = "6f099d049fd1768c9e078ff405cdcfc7"

@app.get("/")
def root():
    return {"message": "Asthma Environmental Risk API is running"}

@app.get("/airquality")
async def get_air_quality(
    lat: float = Query(..., description="Latitude"),
    lon: float = Query(..., description="Longitude")
):
    # --- AirVisual AQI ---
    airvisual_url = f"https://api.airvisual.com/v2/nearest_city?lat={lat}&lon={lon}&key={AIRVISUAL_API_KEY}"
    async with httpx.AsyncClient() as client:
        airvisual_response = await client.get(airvisual_url)
        airvisual_data = airvisual_response.json()

    if airvisual_data.get("status") != "success":
        return {"status": "fail", "message": airvisual_data.get("data", {}).get("message", "API error")}

    pollution = airvisual_data["data"]["current"]["pollution"]
    aqius = pollution["aqius"]
    mainus = pollution["mainus"]

    # --- OpenWeather current weather ---
    weather_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"lat": lat, "lon": lon, "appid": OPENWEATHER_API_KEY, "units": "metric"}
    async with httpx.AsyncClient() as client:
        weather_response = await client.get(weather_url, params=params)
        weather_data = weather_response.json()

    temperature = weather_data["main"]["temp"]
    humidity = weather_data["main"]["humidity"]
    wind_speed = weather_data["wind"]["speed"]

    # --- Asthma risk categorization (simple for MVP) ---
    if aqius <= 50:
        risk = "Low"
    elif aqius <= 100:
        risk = "Moderate"
    elif aqius <= 150:
        risk = "High"
    elif aqius <= 200:
        risk = "Very High"
    else:
        risk = "Hazardous"

    # --- Unified JSON response ---
    return {
        "city": airvisual_data["data"]["city"],
        "state": airvisual_data["data"]["state"],
        "country": airvisual_data["data"]["country"],
        "aqius": aqius,
        "main_pollutant": mainus,
        "temperature": temperature,
        "humidity": humidity,
        "wind_speed": wind_speed,
        "asthma_risk": risk
    }

