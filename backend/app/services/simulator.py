"""IoT Sensor Data Simulator - generates realistic sensor readings."""

import math
import random
import uuid
from datetime import datetime, timezone

from app.core.config import settings


class IoTSimulator:
    """Simulates IoT sensor data for all heating zones."""

    SENSOR_TYPES = [
        {"type": "temperature", "unit": "°C", "base": 75.0, "std": 3.0},
        {"type": "pressure", "unit": "bar", "base": 6.0, "std": 0.5},
        {"type": "flow_rate", "unit": "m³/h", "base": 45.0, "std": 5.0},
        {"type": "humidity", "unit": "%", "base": 55.0, "std": 10.0},
        {"type": "return_temp", "unit": "°C", "base": 45.0, "std": 3.0},
        {"type": "supply_temp", "unit": "°C", "base": 85.0, "std": 3.0},
    ]

    def __init__(self):
        self.sensors: dict[str, dict] = {}
        self._initialize_sensors()

    def _initialize_sensors(self):
        """Create sensors for each zone."""
        for zone in settings.zones:
            for sensor_def in self.SENSOR_TYPES:
                zone_prefix = zone[:3].upper()
                type_prefix = sensor_def["type"][:4].upper()
                uid = uuid.uuid4().hex[:4]
                sensor_id = f"{zone_prefix}-{type_prefix}-{uid}"
                self.sensors[sensor_id] = {
                    "sensor_id": sensor_id,
                    "zone_id": zone,
                    "sensor_type": sensor_def["type"],
                    "unit": sensor_def["unit"],
                    "base_value": sensor_def["base"],
                    "std": sensor_def["std"],
                }

    def generate_readings(self, zone_id: str | None = None) -> list[dict]:
        """Generate current sensor readings for one or all zones."""
        readings = []
        now = datetime.now(timezone.utc)
        hour = now.hour

        time_factor = 1.0 + 0.2 * math.sin((hour - 6) * math.pi / 12)

        for sensor_id, sensor in self.sensors.items():
            if zone_id and sensor["zone_id"] != zone_id:
                continue

            base = sensor["base_value"] * time_factor
            value = round(base + random.gauss(0, sensor["std"]), 2)

            status = "normal"
            deviation = abs(value - sensor["base_value"]) / sensor["std"]
            if deviation > 3.0:
                status = "critical"
            elif deviation > 2.0:
                status = "warning"

            readings.append(
                {
                    "sensor_id": sensor_id,
                    "zone_id": sensor["zone_id"],
                    "sensor_type": sensor["sensor_type"],
                    "value": value,
                    "unit": sensor["unit"],
                    "timestamp": now.isoformat(),
                    "status": status,
                }
            )

        return readings

    def get_sensor_stats(self, zone_id: str | None = None) -> dict:
        """Get sensor statistics."""
        readings = self.generate_readings(zone_id)
        total = len(readings)
        warning = sum(1 for r in readings if r["status"] == "warning")
        critical = sum(1 for r in readings if r["status"] == "critical")
        active = total - critical  # critical sensors considered possibly offline

        return {
            "total_sensors": total,
            "active_sensors": active,
            "warning_count": warning,
            "critical_count": critical,
        }


# Global simulator instance
iot_simulator = IoTSimulator()
