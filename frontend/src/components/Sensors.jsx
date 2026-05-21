import { useState } from 'react';
import { Radio, Filter } from 'lucide-react';
import { api } from '../services/api';
import { useApi } from '../hooks/useApi';

const STATUS_COLORS = {
  normal: '#10b981',
  warning: '#f59e0b',
  critical: '#ef4444',
};

const STATUS_LABELS = {
  normal: 'Normal',
  warning: 'Ogohlantirish',
  critical: 'Kritik',
};

const ZONES = [
  null, 'Chilonzor', 'Yunusobod', 'Mirzo Ulugbek', 'Sergeli', 'Yakkasaroy',
];

export default function Sensors() {
  const [selectedZone, setSelectedZone] = useState(null);
  const { data, loading, error } = useApi(
    () => api.getSensors(selectedZone),
    [selectedZone],
    10000,
  );

  if (loading) return <div className="loading">Sensorlar yuklanmoqda...</div>;
  if (error) return <div className="error">Xatolik: {error}</div>;
  if (!data) return null;

  return (
    <div className="sensors">
      <div className="sensors-header">
        <h2 className="section-title">
          <Radio size={20} /> IoT sensorlar
        </h2>
        <div className="zone-filter">
          <Filter size={16} />
          {ZONES.map((zone) => (
            <button
              key={zone || 'all'}
              className={`time-btn ${selectedZone === zone ? 'active' : ''}`}
              onClick={() => setSelectedZone(zone)}
            >
              {zone || 'Hammasi'}
            </button>
          ))}
        </div>
      </div>

      <div className="sensor-stats">
        <div className="s-stat">
          <span className="s-count">{data.total_sensors}</span>
          <span className="s-label">Jami</span>
        </div>
        <div className="s-stat">
          <span className="s-count green">{data.active_sensors}</span>
          <span className="s-label">Faol</span>
        </div>
        <div className="s-stat">
          <span className="s-count yellow">{data.warning_count}</span>
          <span className="s-label">Ogohlantirish</span>
        </div>
        <div className="s-stat">
          <span className="s-count red">{data.critical_count}</span>
          <span className="s-label">Kritik</span>
        </div>
      </div>

      <div className="sensor-table-wrapper">
        <table className="sensor-table">
          <thead>
            <tr>
              <th>Sensor ID</th>
              <th>Zona</th>
              <th>Turi</th>
              <th>Qiymat</th>
              <th>Holat</th>
            </tr>
          </thead>
          <tbody>
            {data.readings.slice(0, 30).map((r) => (
              <tr key={r.sensor_id}>
                <td className="sensor-id">{r.sensor_id}</td>
                <td>{r.zone_id}</td>
                <td>{r.sensor_type}</td>
                <td className="sensor-value">{r.value} {r.unit}</td>
                <td>
                  <span
                    className="sensor-status"
                    style={{
                      backgroundColor: `${STATUS_COLORS[r.status]}20`,
                      color: STATUS_COLORS[r.status],
                    }}
                  >
                    {STATUS_LABELS[r.status]}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
