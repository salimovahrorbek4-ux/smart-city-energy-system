"""AI Engine - Predictive heating, anomaly detection, zone optimization."""

import math
import random
import uuid
from datetime import datetime, timezone

import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.linear_model import LinearRegression

from app.core.config import settings


class HeatDemandPredictor:
    """Predicts heat demand based on weather, time, and zone data."""

    def __init__(self):
        self.model = LinearRegression()
        self._train_model()

    def _train_model(self):
        """Train with synthetic historical data."""
        np.random.seed(42)
        n_samples = 1000

        outdoor_temps = np.random.uniform(-15, 35, n_samples)
        hours = np.random.randint(0, 24, n_samples)
        wind_speeds = np.random.uniform(0, 15, n_samples)
        humidity = np.random.uniform(20, 95, n_samples)

        X = np.column_stack([outdoor_temps, hours, wind_speeds, humidity])

        base_demand = 100 - 3.5 * outdoor_temps
        time_factor = np.where(
            (hours >= 6) & (hours <= 9), 1.3, np.where((hours >= 17) & (hours <= 22), 1.4, 0.8)
        )
        wind_factor = 1 + wind_speeds * 0.02
        y = base_demand * time_factor * wind_factor + np.random.normal(0, 5, n_samples)
        y = np.maximum(y, 0)

        self.model.fit(X, y)

    def predict(
        self,
        outdoor_temp: float,
        hour: int,
        wind_speed: float,
        humidity: float,
    ) -> float:
        """Predict heat demand in kW for given conditions."""
        X = np.array([[outdoor_temp, hour, wind_speed, humidity]])
        prediction = float(self.model.predict(X)[0])
        return max(0, round(prediction, 2))

    def predict_forecast(self, weather_forecast: list[dict]) -> list[dict]:
        """Generate demand predictions for a weather forecast."""
        predictions = []
        for entry in weather_forecast:
            ts = entry.get("timestamp", "")
            if isinstance(ts, str):
                try:
                    dt = datetime.fromisoformat(ts)
                except ValueError:
                    dt = datetime.now(timezone.utc)
            else:
                dt = ts

            temp = entry.get("temperature", 5.0)
            humidity = entry.get("humidity", 60.0)
            wind = entry.get("wind_speed", 3.0) if "wind_speed" in entry else 3.0

            demand = self.predict(temp, dt.hour, wind, humidity)
            confidence = min(0.95, 0.75 + random.uniform(0, 0.2))

            predictions.append(
                {
                    "timestamp": ts,
                    "predicted_temp": temp,
                    "predicted_demand_kw": demand,
                    "confidence": round(confidence, 2),
                    "weather_condition": entry.get("condition", "Unknown"),
                }
            )
        return predictions


class AnomalyDetector:
    """Detects heat loss anomalies in pipe network."""

    def __init__(self):
        self.model = IsolationForest(
            contamination=0.1, random_state=42, n_estimators=100
        )
        self._train_model()

    def _train_model(self):
        """Train with synthetic normal operation data."""
        np.random.seed(42)
        n_samples = 500

        inlet_temps = np.random.normal(80, 3, n_samples)
        outlet_temps = inlet_temps - np.random.normal(5, 1, n_samples)
        pressures = np.random.normal(6, 0.5, n_samples)
        flow_rates = np.random.normal(50, 5, n_samples)

        X = np.column_stack([inlet_temps, outlet_temps, pressures, flow_rates])
        self.model.fit(X)

    def detect_anomalies(self, zone_id: str) -> list[dict]:
        """Generate heat loss alerts for a zone."""
        alerts = []
        pipe_segments = [
            "Magistral quvur A",
            "Magistral quvur B",
            "Tarqatish quvuri 1",
            "Tarqatish quvuri 2",
            "Tarqatish quvuri 3",
            "Ulanish quvuri",
        ]

        for segment in pipe_segments:
            inlet_t = random.gauss(80, 3)
            outlet_t = inlet_t - random.gauss(5, 2)
            pressure = random.gauss(6, 0.8)
            flow_rate = random.gauss(50, 8)

            X = np.array([[inlet_t, outlet_t, pressure, flow_rate]])
            is_anomaly = self.model.predict(X)[0] == -1
            score = float(self.model.score_samples(X)[0])

            if is_anomaly or score < -0.3:
                loss_percent = round(random.uniform(5, 25), 1)
                loss_kw = round(loss_percent * random.uniform(2, 10), 2)

                severity = "low"
                if loss_percent > 15:
                    severity = "high"
                elif loss_percent > 10:
                    severity = "medium"
                if loss_percent > 20:
                    severity = "critical"

                description = _get_anomaly_description(severity, loss_percent, segment)

                alerts.append(
                    {
                        "alert_id": str(uuid.uuid4())[:8],
                        "zone_id": zone_id,
                        "pipe_segment": segment,
                        "loss_percent": loss_percent,
                        "estimated_loss_kw": loss_kw,
                        "location_lat": settings.city_lat + random.uniform(-0.05, 0.05),
                        "location_lon": settings.city_lon + random.uniform(-0.05, 0.05),
                        "severity": severity,
                        "detected_at": datetime.now(timezone.utc).isoformat(),
                        "description": description,
                    }
                )

        return alerts


class ZoneOptimizer:
    """Optimizes heating for each zone independently."""

    def optimize_zone(
        self,
        zone_id: str,
        outdoor_temp: float,
        target_temp: float = 22.0,
    ) -> dict:
        """Calculate optimal pump speed, valve position, and heat output for a zone."""
        temp_diff = target_temp - outdoor_temp
        base_demand = max(0, temp_diff * 5.0)

        hour = datetime.now(timezone.utc).hour
        if 6 <= hour <= 9:
            time_multiplier = 1.3
        elif 17 <= hour <= 22:
            time_multiplier = 1.4
        elif 0 <= hour <= 5:
            time_multiplier = 0.7
        else:
            time_multiplier = 1.0

        demand = base_demand * time_multiplier
        pump_speed = min(100, max(20, demand / 2.0))
        valve_position = min(100, max(10, demand / 1.8))

        zone_idx = settings.zones.index(zone_id) if zone_id in settings.zones else 0
        population_factor = 0.5 + (zone_idx % 5) * 0.15

        current_indoor = target_temp + random.gauss(0, 0.5)
        efficiency = min(98, 75 + random.uniform(0, 20))

        status = "optimal"
        if abs(current_indoor - target_temp) > 2:
            status = "warning"
        if abs(current_indoor - target_temp) > 4:
            status = "critical"

        return {
            "zone_id": zone_id,
            "name": zone_id,
            "current_temp": round(current_indoor, 1),
            "target_temp": target_temp,
            "outdoor_temp": round(outdoor_temp, 1),
            "humidity": round(random.uniform(40, 75), 1),
            "heat_demand_kw": round(demand * population_factor, 2),
            "pump_speed_percent": round(pump_speed, 1),
            "valve_position_percent": round(valve_position, 1),
            "population_density": round(population_factor, 2),
            "efficiency_percent": round(efficiency, 1),
            "status": status,
        }


class SmartGridManager:
    """Manages energy sources and thermal storage."""

    def get_grid_status(self) -> dict:
        """Get current smart grid status."""
        hour = datetime.now(timezone.utc).hour

        solar_factor = max(0, math.sin((hour - 6) * math.pi / 12)) if 6 <= hour <= 18 else 0
        wind_factor = 0.3 + 0.4 * math.sin(hour * math.pi / 8)

        sources = [
            {
                "source_type": "solar",
                "capacity_kw": 5000,
                "current_output_kw": round(5000 * solar_factor * random.uniform(0.8, 1.0), 1),
                "utilization_percent": round(solar_factor * 100, 1),
                "status": "active" if solar_factor > 0.1 else "standby",
                "co2_emission_kg_per_kwh": 0.0,
            },
            {
                "source_type": "wind",
                "capacity_kw": 3000,
                "current_output_kw": round(3000 * wind_factor * random.uniform(0.7, 1.0), 1),
                "utilization_percent": round(wind_factor * 100, 1),
                "status": "active",
                "co2_emission_kg_per_kwh": 0.0,
            },
            {
                "source_type": "gas",
                "capacity_kw": 15000,
                "current_output_kw": round(15000 * random.uniform(0.4, 0.7), 1),
                "utilization_percent": round(random.uniform(40, 70), 1),
                "status": "active",
                "co2_emission_kg_per_kwh": 0.2,
            },
            {
                "source_type": "nuclear",
                "capacity_kw": 10000,
                "current_output_kw": round(10000 * random.uniform(0.85, 0.95), 1),
                "utilization_percent": round(random.uniform(85, 95), 1),
                "status": "active",
                "co2_emission_kg_per_kwh": 0.01,
            },
            {
                "source_type": "heat_pump",
                "capacity_kw": 4000,
                "current_output_kw": round(
                    4000 * (solar_factor * 0.6 + 0.3) * random.uniform(0.8, 1.0), 1
                ),
                "utilization_percent": round((solar_factor * 60 + 30), 1),
                "status": "active",
                "co2_emission_kg_per_kwh": 0.05,
            },
        ]

        total_gen = sum(s["current_output_kw"] for s in sources)
        total_demand = total_gen * random.uniform(0.85, 1.05)
        renewable = sum(
            s["current_output_kw"] for s in sources if s["source_type"] in ("solar", "wind")
        )
        co2_saved = renewable * 0.2

        storage_capacity = 50000.0
        storage_level = storage_capacity * (0.3 + solar_factor * 0.4)

        return {
            "sources": sources,
            "total_generation_kw": round(total_gen, 1),
            "total_demand_kw": round(total_demand, 1),
            "grid_balance_kw": round(total_gen - total_demand, 1),
            "thermal_storage_kwh": round(storage_level, 1),
            "thermal_storage_capacity_kwh": storage_capacity,
            "renewable_percent": round(renewable / total_gen * 100, 1) if total_gen > 0 else 0,
            "co2_saved_kg": round(co2_saved, 1),
        }


def _get_anomaly_description(severity: str, loss_pct: float, segment: str) -> str:
    descriptions = {
        "low": (
            f"{segment}da kichik issiqlik yo'qotilishi"
            f" ({loss_pct}%) aniqlandi. Monitoring davom ettirilmoqda."
        ),
        "medium": (
            f"{segment}da o'rtacha issiqlik yo'qotilishi"
            f" ({loss_pct}%). Tekshirish tavsiya etiladi."
        ),
        "high": (
            f"{segment}da katta issiqlik yo'qotilishi"
            f" ({loss_pct}%)! Tezkor ta'mirlash kerak."
        ),
        "critical": (
            f"OGOHLANTIRISH: {segment}da jiddiy sizib chiqish"
            f" ({loss_pct}%)! Darhol chora ko'ring!"
        ),
    }
    return descriptions.get(severity, f"{segment}da anomaliya aniqlandi.")


# Global instances
heat_predictor = HeatDemandPredictor()
anomaly_detector = AnomalyDetector()
zone_optimizer = ZoneOptimizer()
smart_grid = SmartGridManager()
