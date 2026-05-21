"""Pydantic schemas for API request/response models."""

from datetime import datetime

from pydantic import BaseModel


# --- Zone Models ---
class ZoneStatus(BaseModel):
    zone_id: str
    name: str
    current_temp: float
    target_temp: float
    outdoor_temp: float
    humidity: float
    heat_demand_kw: float
    pump_speed_percent: float
    valve_position_percent: float
    population_density: float
    efficiency_percent: float
    status: str  # "optimal", "warning", "critical"


class ZoneListResponse(BaseModel):
    zones: list[ZoneStatus]
    total_heat_demand_kw: float
    avg_efficiency: float


# --- Sensor Models ---
class SensorReading(BaseModel):
    sensor_id: str
    zone_id: str
    sensor_type: str  # "temperature", "pressure", "flow_rate", "humidity"
    value: float
    unit: str
    timestamp: datetime
    status: str  # "normal", "warning", "critical"


class SensorDataResponse(BaseModel):
    readings: list[SensorReading]
    total_sensors: int
    active_sensors: int
    warning_count: int
    critical_count: int


# --- Prediction Models ---
class HeatPrediction(BaseModel):
    timestamp: datetime
    predicted_temp: float
    predicted_demand_kw: float
    confidence: float
    weather_condition: str


class PredictionResponse(BaseModel):
    zone_id: str | None
    predictions: list[HeatPrediction]
    total_predicted_demand_kw: float
    energy_savings_percent: float
    recommendation: str


# --- Heat Loss Models ---
class HeatLossAlert(BaseModel):
    alert_id: str
    zone_id: str
    pipe_segment: str
    loss_percent: float
    estimated_loss_kw: float
    location_lat: float
    location_lon: float
    severity: str  # "low", "medium", "high", "critical"
    detected_at: datetime
    description: str


class HeatLossResponse(BaseModel):
    alerts: list[HeatLossAlert]
    total_loss_kw: float
    total_loss_percent: float
    estimated_daily_cost_usd: float


# --- Smart Grid Models ---
class EnergySource(BaseModel):
    source_type: str  # "solar", "wind", "gas", "nuclear", "heat_pump"
    capacity_kw: float
    current_output_kw: float
    utilization_percent: float
    status: str
    co2_emission_kg_per_kwh: float


class SmartGridStatus(BaseModel):
    sources: list[EnergySource]
    total_generation_kw: float
    total_demand_kw: float
    grid_balance_kw: float
    thermal_storage_kwh: float
    thermal_storage_capacity_kwh: float
    renewable_percent: float
    co2_saved_kg: float


# --- Dashboard Models ---
class DashboardSummary(BaseModel):
    total_zones: int
    active_zones: int
    total_sensors: int
    avg_indoor_temp: float
    avg_outdoor_temp: float
    total_heat_demand_kw: float
    total_generation_kw: float
    energy_savings_percent: float
    renewable_energy_percent: float
    co2_saved_today_kg: float
    heat_loss_alerts: int
    system_efficiency_percent: float
    ai_predictions_accuracy: float
    cost_savings_today_usd: float


# --- Analytics Models ---
class EnergyAnalytics(BaseModel):
    period: str
    total_consumption_kwh: float
    total_generation_kwh: float
    savings_kwh: float
    savings_percent: float
    cost_savings_usd: float
    co2_reduction_kg: float
    peak_demand_kw: float
    avg_efficiency: float
    hourly_data: list[dict]
