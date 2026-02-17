import httpx
from core.config import settings

BASE_URL = "https://api.weatherapi.com/v1/current.json"

async def get_weather(city: str) -> dict:
    """
    Fetch current weather for a given city.
    """
    params = {
        "q": city,
        "key": settings.WEATHER_API_KEY,
        "aqi": "no"
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(BASE_URL, params=params)
            response.raise_for_status()
            return response.json()
    except httpx.HTTPStatusError as e:
        print(f"HTTP error occurred: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")