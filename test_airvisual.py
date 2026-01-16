import httpx

# Use your new API key
AIRVISUAL_API_KEY = "7a58400d-9bd4-4b19-b96c-c9c755700697"

# Example coordinates (San Francisco)
lat = 37.7749
lon = -122.4194

# AirVisual API URL
url = f"https://api.airvisual.com/v2/nearest_city?lat={lat}&lon={lon}&key={AIRVISUAL_API_KEY}"

response = httpx.get(url)
print(response.json())
