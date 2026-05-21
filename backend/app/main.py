"""Smart City Energy System - AI-powered District Heating for Uzbekistan."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "AI bilan boshqariladigan aqlli shahar isitish tizimi. "
        "Toshkent uchun district heating, smart grid va IoT monitoring."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")


@app.get("/")
async def root():
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "description": "Aqlli Shahar Energiya Tizimi - O'zbekiston",
        "endpoints": {
            "dashboard": "/api/dashboard",
            "zones": "/api/zones",
            "sensors": "/api/sensors",
            "predictions": "/api/predictions",
            "heat_loss": "/api/heat-loss",
            "smart_grid": "/api/smart-grid",
            "analytics": "/api/analytics",
            "weather": "/api/weather",
            "docs": "/docs",
        },
    }
