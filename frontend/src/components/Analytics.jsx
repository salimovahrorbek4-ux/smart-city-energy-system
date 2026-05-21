import { useState } from 'react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';
import { BarChart3, Calendar } from 'lucide-react';
import { api } from '../services/api';
import { useApi } from '../hooks/useApi';

export default function Analytics() {
  const [period, setPeriod] = useState('today');
  const { data, loading, error } = useApi(() => api.getAnalytics(period), [period], 60000);

  if (loading) return <div className="loading">Analitika yuklanmoqda...</div>;
  if (error) return <div className="error">Xatolik: {error}</div>;
  if (!data) return null;

  const chartData = data.hourly_data.map((h, i) => ({
    vaqt: `${i}`,
    iste_mol: h.consumption_kwh,
    ishlab_chiqarish: h.generation_kwh,
    samaradorlik: h.efficiency,
  }));

  const periodLabels = { today: 'Bugun', week: 'Hafta', month: 'Oy' };

  return (
    <div className="analytics">
      <div className="analytics-header">
        <h2 className="section-title">
          <BarChart3 size={20} /> Energiya analitikasi
        </h2>
        <div className="period-selector">
          <Calendar size={16} />
          {Object.entries(periodLabels).map(([key, label]) => (
            <button
              key={key}
              className={`time-btn ${period === key ? 'active' : ''}`}
              onClick={() => setPeriod(key)}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      <div className="analytics-stats">
        <div className="a-stat">
          <span className="a-label">Iste'mol</span>
          <span className="a-value">{data.total_consumption_kwh.toLocaleString()} kWh</span>
        </div>
        <div className="a-stat">
          <span className="a-label">Ishlab chiqarish</span>
          <span className="a-value">{data.total_generation_kwh.toLocaleString()} kWh</span>
        </div>
        <div className="a-stat">
          <span className="a-label">Tejash</span>
          <span className="a-value green">{data.savings_kwh.toLocaleString()} kWh ({data.savings_percent}%)</span>
        </div>
        <div className="a-stat">
          <span className="a-label">Pul tejami</span>
          <span className="a-value green">${data.cost_savings_usd.toLocaleString()}</span>
        </div>
        <div className="a-stat">
          <span className="a-label">CO₂ kamaytirish</span>
          <span className="a-value green">{data.co2_reduction_kg.toLocaleString()} kg</span>
        </div>
        <div className="a-stat">
          <span className="a-label">O'rtacha samaradorlik</span>
          <span className="a-value">{data.avg_efficiency}%</span>
        </div>
      </div>

      <div className="chart-container">
        <h3>Energiya iste'moli va ishlab chiqarish</h3>
        <ResponsiveContainer width="100%" height={350}>
          <AreaChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
            <XAxis dataKey="vaqt" stroke="#9ca3af" />
            <YAxis stroke="#9ca3af" />
            <Tooltip
              contentStyle={{ backgroundColor: '#1f2937', border: '1px solid #374151', borderRadius: '8px' }}
            />
            <Legend />
            <Area
              type="monotone"
              dataKey="iste_mol"
              stroke="#ef4444"
              fill="#ef444420"
              strokeWidth={2}
              name="Iste'mol (kWh)"
            />
            <Area
              type="monotone"
              dataKey="ishlab_chiqarish"
              stroke="#10b981"
              fill="#10b98120"
              strokeWidth={2}
              name="Ishlab chiqarish (kWh)"
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
