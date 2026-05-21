import { MapPin, Thermometer, Gauge, Activity } from 'lucide-react';
import { api } from '../services/api';
import { useApi } from '../hooks/useApi';

const STATUS_COLORS = {
  optimal: '#10b981',
  warning: '#f59e0b',
  critical: '#ef4444',
};

const STATUS_LABELS = {
  optimal: 'Optimal',
  warning: 'Ogohlantirish',
  critical: 'Kritik',
};

export default function ZoneMap() {
  const { data, loading, error } = useApi(api.getZones, [], 15000);

  if (loading) return <div className="loading">Zonalar yuklanmoqda...</div>;
  if (error) return <div className="error">Xatolik: {error}</div>;
  if (!data) return null;

  return (
    <div className="zone-map">
      <h2 className="section-title">
        <MapPin size={20} /> Isitish zonalari — Toshkent
      </h2>
      <div className="zone-summary">
        <span>Umumiy talab: <strong>{data.total_heat_demand_kw.toLocaleString()} kW</strong></span>
        <span>O'rtacha samaradorlik: <strong>{data.avg_efficiency}%</strong></span>
      </div>
      <div className="zones-grid">
        {data.zones.map((zone) => (
          <div
            key={zone.zone_id}
            className="zone-card"
            style={{ borderLeftColor: STATUS_COLORS[zone.status] }}
          >
            <div className="zone-header">
              <h3>{zone.name}</h3>
              <span
                className="zone-status"
                style={{ backgroundColor: `${STATUS_COLORS[zone.status]}20`, color: STATUS_COLORS[zone.status] }}
              >
                {STATUS_LABELS[zone.status]}
              </span>
            </div>
            <div className="zone-metrics">
              <div className="zone-metric">
                <Thermometer size={14} />
                <span>{zone.current_temp}°C / {zone.target_temp}°C</span>
              </div>
              <div className="zone-metric">
                <Activity size={14} />
                <span>{zone.heat_demand_kw.toLocaleString()} kW</span>
              </div>
              <div className="zone-metric">
                <Gauge size={14} />
                <span>Samaradorlik: {zone.efficiency_percent}%</span>
              </div>
            </div>
            <div className="zone-controls">
              <div className="control-bar">
                <span>Nasos: {zone.pump_speed_percent}%</span>
                <div className="progress-bar">
                  <div
                    className="progress-fill"
                    style={{
                      width: `${zone.pump_speed_percent}%`,
                      backgroundColor: STATUS_COLORS[zone.status],
                    }}
                  />
                </div>
              </div>
              <div className="control-bar">
                <span>Klapan: {zone.valve_position_percent}%</span>
                <div className="progress-bar">
                  <div
                    className="progress-fill"
                    style={{
                      width: `${zone.valve_position_percent}%`,
                      backgroundColor: '#3b82f6',
                    }}
                  />
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
