from fastapi import APIRouter
from tools.weather_tool import get_weather

router = APIRouter(prefix="/weather", tags=["Travel"])

@router.get("/{city}")
async def fetch_weather(city: str):
    """
    Get current weather for a specified city.
    """
    weather = await get_weather(city)
    return weather