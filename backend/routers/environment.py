from fastapi import APIRouter, Query
import httpx
import os

router = APIRouter(prefix="/environment", tags=["Environment"])

AIRVISUAL_API_KEY = os.getenv("AIRVISUAL_API_KEY")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

@router.get("/current")
async def get_environment(lat: float = Query(...), lon: float = Query(...)):
    airvisual_url = (
        f"https://api.airvisual.com/v2/nearest_city"
        f"?lat={lat}&lon={lon}&key={AIRVISUAL_API_KEY}"
    )

    weather_url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?lat={lat}&lon={lon}&units=metric&appid={OPENWEATHER_API_KEY}"
    )

    async with httpx.AsyncClient() as client:
        air = await client.get(airvisual_url)
        weather = await client.get(weather_url)

    air_data = air.json()["data"]["current"]["pollution"]
    weather_data = weather.json()["main"]
    wind = weather.json()["wind"]

    return {
        "aqi_us": air_data["aqius"],
        "main_pollutant": air_data["mainus"],
        "temperature": weather_data["temp"],
        "humidity": weather_data["humidity"],
        "wind_speed": wind["speed"],
    }

