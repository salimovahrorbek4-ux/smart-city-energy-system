"""Weather data service - fetches real weather data from Open-Meteo API."""

import math
from datetime import datetime, timedelta, timezone

import httpx

from app.core.config import settings


async def get_current_weather() -> dict:
    """Fetch current weather for Tashkent from Open-Meteo API."""
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(
                settings.weather_api_url,
                params={
                    "latitude": settings.city_lat,
                    "longitude": settings.city_lon,
                    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
                    "timezone": "Asia/Tashkent",
                },
            )
            response.raise_for_status()
            data = response.json()
            current = data.get("current", {})
            return {
                "temperature": current.get("temperature_2m", 5.0),
                "humidity": current.get("relative_humidity_2m", 60.0),
                "wind_speed": current.get("wind_speed_10m", 3.0),
                "weather_code": current.get("weather_code", 0),
                "condition": _weather_code_to_condition(current.get("weather_code", 0)),
            }
    except Exception:
        return _generate_simulated_weather()


async def get_weather_forecast(hours: int = 24) -> list[dict]:
    """Fetch hourly weather forecast for Tashkent."""
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(
                settings.weather_api_url,
                params={
                    "latitude": settings.city_lat,
                    "longitude": settings.city_lon,
                    "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
                    "forecast_days": max(1, hours // 24 + 1),
                    "timezone": "Asia/Tashkent",
                },
            )
            response.raise_for_status()
            data = response.json()
            hourly = data.get("hourly", {})
            forecasts = []
            times = hourly.get("time", [])
            temps = hourly.get("temperature_2m", [])
            humidities = hourly.get("relative_humidity_2m", [])
            codes = hourly.get("weather_code", [])

            for i in range(min(hours, len(times))):
                forecasts.append(
                    {
                        "timestamp": times[i],
                        "temperature": temps[i] if i < len(temps) else 5.0,
                        "humidity": humidities[i] if i < len(humidities) else 60.0,
                        "weather_code": codes[i] if i < len(codes) else 0,
                        "condition": _weather_code_to_condition(
                            codes[i] if i < len(codes) else 0
                        ),
                    }
                )
            return forecasts
    except Exception:
        return _generate_simulated_forecast(hours)


def _weather_code_to_condition(code: int) -> str:
    """Convert WMO weather code to human-readable condition."""
    if code == 0:
        return "Ochiq havo"
    elif code in (1, 2, 3):
        return "Qisman bulutli"
    elif code in (45, 48):
        return "Tumanli"
    elif code in (51, 53, 55, 56, 57):
        return "Mayda yomg'ir"
    elif code in (61, 63, 65, 66, 67):
        return "Yomg'ir"
    elif code in (71, 73, 75, 77):
        return "Qor"
    elif code in (80, 81, 82):
        return "Kuchli yomg'ir"
    elif code in (85, 86):
        return "Qor yog'ishi"
    elif code in (95, 96, 99):
        return "Momaqaldiroq"
    return "Noma'lum"


def _generate_simulated_weather() -> dict:
    """Generate simulated weather data as fallback."""
    now = datetime.now(timezone.utc)
    hour = now.hour
    base_temp = -2.0 + 8.0 * math.sin((hour - 6) * math.pi / 12)
    return {
        "temperature": round(base_temp, 1),
        "humidity": round(60 + 15 * math.sin(hour * math.pi / 12), 1),
        "wind_speed": round(3 + 2 * math.sin(hour * math.pi / 8), 1),
        "weather_code": 0,
        "condition": "Ochiq havo (simulyatsiya)",
    }


def _generate_simulated_forecast(hours: int) -> list[dict]:
    """Generate simulated forecast data as fallback."""
    forecasts = []
    now = datetime.now(timezone.utc)
    for i in range(hours):
        future_time = now + timedelta(hours=i)
        hour = future_time.hour
        base_temp = -2.0 + 8.0 * math.sin((hour - 6) * math.pi / 12)
        forecasts.append(
            {
                "timestamp": future_time.isoformat(),
                "temperature": round(base_temp + (i * 0.1), 1),
                "humidity": round(60 + 15 * math.sin(hour * math.pi / 12), 1),
                "weather_code": 0,
                "condition": "Simulyatsiya",
            }
        )
    return forecasts
