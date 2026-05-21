"""Application configuration."""

from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "Smart City Energy System"
    app_version: str = "1.0.0"
    debug: bool = True
    database_url: str = "sqlite:///./data/energy_system.db"
    weather_api_url: str = "https://api.open-meteo.com/v1/forecast"

    # Tashkent coordinates
    city_lat: float = 41.2995
    city_lon: float = 69.2401

    # AI Model settings
    prediction_hours: int = 24
    anomaly_threshold: float = 2.0
    optimization_interval_minutes: int = 15

    # Zones (Tashkent districts)
    zones: list[str] = [
        "Chilonzor",
        "Yunusobod",
        "Mirzo Ulugbek",
        "Sergeli",
        "Yakkasaroy",
        "Shayxontohur",
        "Olmazar",
        "Bektemir",
        "Mirobod",
        "Uchtepa",
        "Yashnobod",
    ]


settings = Settings()
