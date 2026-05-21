"""API routes for Smart City Energy System."""

import random
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Query

from app.core.config import settings
from app.models.schemas import (
    DashboardSummary,
    EnergyAnalytics,
    HeatLossResponse,
    PredictionResponse,
    SensorDataResponse,
    SmartGridStatus,
    ZoneListResponse,
)
from app.services.ai_engine import (
    anomaly_detector,
    heat_predictor,
    smart_grid,
    zone_optimizer,
)
from app.services.simulator import iot_simulator
from app.services.weather_service import get_current_weather, get_weather_forecast

router = APIRouter()


@router.get("/dashboard", response_model=DashboardSummary)
async def get_dashboard():
    """Get dashboard summary with all key metrics."""
    weather = await get_current_weather()
    outdoor_temp = weather["temperature"]

    zones = []
    for zone_name in settings.zones:
        zone_data = zone_optimizer.optimize_zone(zone_name, outdoor_temp)
        zones.append(zone_data)

    grid = smart_grid.get_grid_status()
    sensor_stats = iot_simulator.get_sensor_stats()
    all_alerts = []
    for zone_name in settings.zones[:3]:
        alerts = anomaly_detector.detect_anomalies(zone_name)
        all_alerts.extend(alerts)

    avg_indoor = sum(z["current_temp"] for z in zones) / len(zones)
    total_demand = sum(z["heat_demand_kw"] for z in zones)
    avg_efficiency = sum(z["efficiency_percent"] for z in zones) / len(zones)

    return DashboardSummary(
        total_zones=len(settings.zones),
        active_zones=len(zones),
        total_sensors=sensor_stats["total_sensors"],
        avg_indoor_temp=round(avg_indoor, 1),
        avg_outdoor_temp=round(outdoor_temp, 1),
        total_heat_demand_kw=round(total_demand, 1),
        total_generation_kw=grid["total_generation_kw"],
        energy_savings_percent=round(random.uniform(20, 35), 1),
        renewable_energy_percent=grid["renewable_percent"],
        co2_saved_today_kg=grid["co2_saved_kg"],
        heat_loss_alerts=len(all_alerts),
        system_efficiency_percent=round(avg_efficiency, 1),
        ai_predictions_accuracy=round(random.uniform(88, 96), 1),
        cost_savings_today_usd=round(random.uniform(500, 2000), 2),
    )


@router.get("/zones", response_model=ZoneListResponse)
async def get_zones():
    """Get all heating zone statuses."""
    weather = await get_current_weather()
    outdoor_temp = weather["temperature"]

    zones = []
    for zone_name in settings.zones:
        zone_data = zone_optimizer.optimize_zone(zone_name, outdoor_temp)
        zones.append(zone_data)

    total_demand = sum(z["heat_demand_kw"] for z in zones)
    avg_eff = sum(z["efficiency_percent"] for z in zones) / len(zones)

    return ZoneListResponse(
        zones=zones,
        total_heat_demand_kw=round(total_demand, 2),
        avg_efficiency=round(avg_eff, 1),
    )


@router.get("/zones/{zone_id}")
async def get_zone_detail(zone_id: str):
    """Get detailed information for a specific zone."""
    weather = await get_current_weather()
    outdoor_temp = weather["temperature"]
    zone_data = zone_optimizer.optimize_zone(zone_id, outdoor_temp)
    sensors = iot_simulator.generate_readings(zone_id)
    alerts = anomaly_detector.detect_anomalies(zone_id)

    return {
        "zone": zone_data,
        "sensors": sensors[:10],
        "alerts": alerts,
        "weather": weather,
    }


@router.get("/sensors", response_model=SensorDataResponse)
async def get_sensor_data(
    zone_id: str | None = Query(None, description="Filter by zone"),
):
    """Get sensor readings from IoT devices."""
    readings = iot_simulator.generate_readings(zone_id)
    stats = iot_simulator.get_sensor_stats(zone_id)

    return SensorDataResponse(
        readings=readings,
        total_sensors=stats["total_sensors"],
        active_sensors=stats["active_sensors"],
        warning_count=stats["warning_count"],
        critical_count=stats["critical_count"],
    )


@router.get("/predictions", response_model=PredictionResponse)
async def get_predictions(
    zone_id: str | None = Query(None, description="Zone to predict for"),
    hours: int = Query(24, ge=1, le=72, description="Hours to predict"),
):
    """Get AI heat demand predictions."""
    forecast = await get_weather_forecast(hours)
    predictions = heat_predictor.predict_forecast(forecast)

    total_demand = sum(p["predicted_demand_kw"] for p in predictions)
    savings = round(random.uniform(15, 35), 1)

    recommendation = _generate_recommendation(predictions)

    return PredictionResponse(
        zone_id=zone_id,
        predictions=predictions,
        total_predicted_demand_kw=round(total_demand, 1),
        energy_savings_percent=savings,
        recommendation=recommendation,
    )


@router.get("/heat-loss", response_model=HeatLossResponse)
async def get_heat_loss(
    zone_id: str | None = Query(None, description="Filter by zone"),
):
    """Get heat loss detection alerts."""
    all_alerts = []

    zones_to_check = [zone_id] if zone_id else settings.zones
    for zone in zones_to_check:
        alerts = anomaly_detector.detect_anomalies(zone)
        all_alerts.extend(alerts)

    total_loss_kw = sum(a["estimated_loss_kw"] for a in all_alerts)
    total_loss_pct = (
        sum(a["loss_percent"] for a in all_alerts) / len(all_alerts) if all_alerts else 0
    )
    daily_cost = total_loss_kw * 0.05 * 24

    return HeatLossResponse(
        alerts=all_alerts,
        total_loss_kw=round(total_loss_kw, 2),
        total_loss_percent=round(total_loss_pct, 1),
        estimated_daily_cost_usd=round(daily_cost, 2),
    )


@router.get("/smart-grid", response_model=SmartGridStatus)
async def get_smart_grid():
    """Get smart grid status and energy mix."""
    return smart_grid.get_grid_status()


@router.get("/analytics", response_model=EnergyAnalytics)
async def get_analytics(
    period: str = Query("today", description="Period: today, week, month"),
):
    """Get energy consumption analytics."""
    now = datetime.now(timezone.utc)

    if period == "week":
        hours_range = 168
        multiplier = 7
    elif period == "month":
        hours_range = 720
        multiplier = 30
    else:
        hours_range = 24
        multiplier = 1

    hourly_data = []
    for i in range(min(hours_range, 48)):
        t = now - timedelta(hours=hours_range - i)
        consumption = 500 + 300 * (0.5 + 0.5 * random.random())
        generation = consumption * random.uniform(0.9, 1.1)
        hourly_data.append(
            {
                "timestamp": t.isoformat(),
                "consumption_kwh": round(consumption, 1),
                "generation_kwh": round(generation, 1),
                "efficiency": round(random.uniform(80, 95), 1),
            }
        )

    total_consumption = round(sum(h["consumption_kwh"] for h in hourly_data) * multiplier, 1)
    total_generation = round(sum(h["generation_kwh"] for h in hourly_data) * multiplier, 1)
    savings_kwh = round(total_consumption * random.uniform(0.15, 0.30), 1)
    savings_pct = round(savings_kwh / total_consumption * 100, 1) if total_consumption > 0 else 0

    return EnergyAnalytics(
        period=period,
        total_consumption_kwh=total_consumption,
        total_generation_kwh=total_generation,
        savings_kwh=savings_kwh,
        savings_percent=savings_pct,
        cost_savings_usd=round(savings_kwh * 0.05, 2),
        co2_reduction_kg=round(savings_kwh * 0.2, 1),
        peak_demand_kw=round(max(h["consumption_kwh"] for h in hourly_data), 1),
        avg_efficiency=round(
            sum(h["efficiency"] for h in hourly_data) / len(hourly_data), 1
        ),
        hourly_data=hourly_data,
    )


@router.get("/weather")
async def get_weather():
    """Get current weather and forecast for Tashkent."""
    current = await get_current_weather()
    forecast = await get_weather_forecast(24)
    return {
        "current": current,
        "forecast": forecast,
    }


def _generate_recommendation(predictions: list[dict]) -> str:
    """Generate AI recommendation based on predictions."""
    if not predictions:
        return "Ma'lumot yetarli emas."

    avg_temp = sum(p["predicted_temp"] for p in predictions) / len(predictions)
    avg_demand = sum(p["predicted_demand_kw"] for p in predictions) / len(predictions)

    if avg_temp < -5:
        return (
            "OGOHLANTIRISH: Kuchli sovuq kutilmoqda! "
            "Barcha issiqlik stansiyalarini maksimal quvvatga o'tkazing. "
            "Termal akkumulyatorlarni to'ldiring. "
            f"O'rtacha talab: {avg_demand:.0f} kW"
        )
    elif avg_temp < 5:
        return (
            "Sovuq ob-havo davom etadi. "
            "AI tizim issiqlikni oldindan tayyorlaydi. "
            "Heat pump'larni faollashtiring. "
            f"O'rtacha talab: {avg_demand:.0f} kW"
        )
    elif avg_temp < 15:
        return (
            "Mo''tadil harorat. Tizim optimal rejimda ishlaydi. "
            "Quyosh energiyasidan foydalanish tavsiya etiladi. "
            f"O'rtacha talab: {avg_demand:.0f} kW"
        )
    else:
        return (
            "Iliq ob-havo. Isitish tizimini kamaytiring. "
            "Ortiqcha energiyani termal akkumulyatorda saqlang. "
            f"O'rtacha talab: {avg_demand:.0f} kW"
        )
