import { useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';
import { Brain, Clock } from 'lucide-react';
import { api } from '../services/api';
import { useApi } from '../hooks/useApi';

export default function Predictions() {
  const [hours, setHours] = useState(24);
  const { data, loading, error } = useApi(() => api.getPredictions(hours), [hours], 60000);

  if (loading) return <div className="loading">AI bashorat yuklanmoqda...</div>;
  if (error) return <div className="error">Xatolik: {error}</div>;
  if (!data) return null;

  const chartData = data.predictions.map((p, i) => ({
    time: `${i}h`,
    harorat: p.predicted_temp,
    talab: p.predicted_demand_kw,
    ishonch: p.confidence * 100,
  }));

  return (
    <div className="predictions">
      <div className="predictions-header">
        <h2 className="section-title">
          <Brain size={20} /> AI Bashorat — Predictive Heating
        </h2>
        <div className="time-selector">
          <Clock size={16} />
          {[24, 48, 72].map((h) => (
            <button
              key={h}
              className={`time-btn ${hours === h ? 'active' : ''}`}
              onClick={() => setHours(h)}
            >
              {h} soat
            </button>
          ))}
        </div>
      </div>

      <div className="prediction-recommendation">
        <strong>AI tavsiyasi:</strong> {data.recommendation}
      </div>

      <div className="prediction-stats">
        <div className="pred-stat">
          <span className="pred-label">Umumiy bashorat talabi</span>
          <span className="pred-value">{data.total_predicted_demand_kw.toLocaleString()} kW</span>
        </div>
        <div className="pred-stat">
          <span className="pred-label">Energiya tejash</span>
          <span className="pred-value green">{data.energy_savings_percent}%</span>
        </div>
      </div>

      <div className="chart-container">
        <h3>Harorat va issiqlik talabi bashorati</h3>
        <ResponsiveContainer width="100%" height={350}>
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
            <XAxis dataKey="time" stroke="#9ca3af" />
            <YAxis yAxisId="temp" stroke="#ef4444" />
            <YAxis yAxisId="demand" orientation="right" stroke="#3b82f6" />
            <Tooltip
              contentStyle={{ backgroundColor: '#1f2937', border: '1px solid #374151', borderRadius: '8px' }}
              labelStyle={{ color: '#9ca3af' }}
            />
            <Legend />
            <Line
              yAxisId="temp"
              type="monotone"
              dataKey="harorat"
              stroke="#ef4444"
              strokeWidth={2}
              dot={false}
              name="Harorat (°C)"
            />
            <Line
              yAxisId="demand"
              type="monotone"
              dataKey="talab"
              stroke="#3b82f6"
              strokeWidth={2}
              dot={false}
              name="Issiqlik talabi (kW)"
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
