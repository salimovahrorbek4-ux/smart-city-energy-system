import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts';
import { Zap, Sun, Wind, Flame, Atom, Battery } from 'lucide-react';
import { api } from '../services/api';
import { useApi } from '../hooks/useApi';

const SOURCE_ICONS = {
  solar: Sun,
  wind: Wind,
  gas: Flame,
  nuclear: Atom,
  heat_pump: Battery,
};

const SOURCE_COLORS = {
  solar: '#f59e0b',
  wind: '#3b82f6',
  gas: '#ef4444',
  nuclear: '#8b5cf6',
  heat_pump: '#10b981',
};

const SOURCE_NAMES = {
  solar: 'Quyosh',
  wind: 'Shamol',
  gas: 'Gaz',
  nuclear: 'Atom',
  heat_pump: 'Issiqlik nasosi',
};

export default function SmartGrid() {
  const { data, loading, error } = useApi(api.getSmartGrid, [], 15000);

  if (loading) return <div className="loading">Smart Grid yuklanmoqda...</div>;
  if (error) return <div className="error">Xatolik: {error}</div>;
  if (!data) return null;

  const chartData = data.sources.map((s) => ({
    name: SOURCE_NAMES[s.source_type] || s.source_type,
    quvvat: s.current_output_kw,
    sig_im: s.capacity_kw,
    color: SOURCE_COLORS[s.source_type] || '#6b7280',
  }));

  const storagePercent = (data.thermal_storage_kwh / data.thermal_storage_capacity_kwh * 100).toFixed(1);

  return (
    <div className="smart-grid">
      <h2 className="section-title">
        <Zap size={20} /> Smart Grid — Energiya tarmog'i
      </h2>

      <div className="grid-overview">
        <div className="grid-stat">
          <span className="grid-label">Ishlab chiqarish</span>
          <span className="grid-value">{data.total_generation_kw.toLocaleString()} kW</span>
        </div>
        <div className="grid-stat">
          <span className="grid-label">Talab</span>
          <span className="grid-value">{data.total_demand_kw.toLocaleString()} kW</span>
        </div>
        <div className="grid-stat">
          <span className="grid-label">Balans</span>
          <span className={`grid-value ${data.grid_balance_kw >= 0 ? 'green' : 'red'}`}>
            {data.grid_balance_kw >= 0 ? '+' : ''}{data.grid_balance_kw.toLocaleString()} kW
          </span>
        </div>
        <div className="grid-stat">
          <span className="grid-label">Qayta tiklanuvchi</span>
          <span className="grid-value green">{data.renewable_percent}%</span>
        </div>
      </div>

      <div className="grid-sources">
        {data.sources.map((source) => {
          const IconComp = SOURCE_ICONS[source.source_type] || Zap;
          const color = SOURCE_COLORS[source.source_type] || '#6b7280';
          return (
            <div key={source.source_type} className="source-card">
              <div className="source-header">
                <IconComp size={20} style={{ color }} />
                <span>{SOURCE_NAMES[source.source_type]}</span>
                <span className={`source-status ${source.status}`}>{source.status}</span>
              </div>
              <div className="source-output">
                {source.current_output_kw.toLocaleString()} / {source.capacity_kw.toLocaleString()} kW
              </div>
              <div className="progress-bar">
                <div
                  className="progress-fill"
                  style={{ width: `${source.utilization_percent}%`, backgroundColor: color }}
                />
              </div>
              <div className="source-meta">
                <span>Foydalanish: {source.utilization_percent}%</span>
                <span>CO₂: {source.co2_emission_kg_per_kwh} kg/kWh</span>
              </div>
            </div>
          );
        })}
      </div>

      <div className="thermal-storage">
        <h3>Termal akkumulyator</h3>
        <div className="storage-bar">
          <div
            className="storage-fill"
            style={{
              width: `${storagePercent}%`,
              backgroundColor: parseFloat(storagePercent) > 70 ? '#10b981' : parseFloat(storagePercent) > 30 ? '#f59e0b' : '#ef4444',
            }}
          />
        </div>
        <div className="storage-info">
          <span>{data.thermal_storage_kwh.toLocaleString()} / {data.thermal_storage_capacity_kwh.toLocaleString()} kWh</span>
          <span>{storagePercent}%</span>
        </div>
      </div>

      <div className="chart-container">
        <h3>Energiya manbalari (kW)</h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
            <XAxis dataKey="name" stroke="#9ca3af" />
            <YAxis stroke="#9ca3af" />
            <Tooltip
              contentStyle={{ backgroundColor: '#1f2937', border: '1px solid #374151', borderRadius: '8px' }}
            />
            <Bar dataKey="quvvat" name="Joriy quvvat (kW)" radius={[4, 4, 0, 0]}>
              {chartData.map((entry, index) => (
                <Cell key={index} fill={entry.color} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
