import { AlertTriangle, Flame, DollarSign } from 'lucide-react';
import { api } from '../services/api';
import { useApi } from '../hooks/useApi';

const SEVERITY_COLORS = {
  low: '#22c55e',
  medium: '#f59e0b',
  high: '#f97316',
  critical: '#ef4444',
};

const SEVERITY_LABELS = {
  low: 'Past',
  medium: "O'rta",
  high: 'Yuqori',
  critical: 'Kritik',
};

export default function HeatLoss() {
  const { data, loading, error } = useApi(api.getHeatLoss, [], 30000);

  if (loading) return <div className="loading">Issiqlik yo'qotish tahlili...</div>;
  if (error) return <div className="error">Xatolik: {error}</div>;
  if (!data) return null;

  return (
    <div className="heat-loss">
      <h2 className="section-title">
        <AlertTriangle size={20} /> Issiqlik yo'qotilishi aniqlash
      </h2>

      <div className="heat-loss-summary">
        <div className="hl-stat">
          <Flame size={18} />
          <div>
            <span className="hl-label">Umumiy yo'qotish</span>
            <span className="hl-value">{data.total_loss_kw.toLocaleString()} kW</span>
          </div>
        </div>
        <div className="hl-stat">
          <AlertTriangle size={18} />
          <div>
            <span className="hl-label">O'rtacha yo'qotish</span>
            <span className="hl-value">{data.total_loss_percent}%</span>
          </div>
        </div>
        <div className="hl-stat">
          <DollarSign size={18} />
          <div>
            <span className="hl-label">Kunlik zarar</span>
            <span className="hl-value">${data.estimated_daily_cost_usd.toLocaleString()}</span>
          </div>
        </div>
      </div>

      <div className="alerts-list">
        {data.alerts.map((alert) => (
          <div
            key={alert.alert_id}
            className="alert-card"
            style={{ borderLeftColor: SEVERITY_COLORS[alert.severity] }}
          >
            <div className="alert-header">
              <div className="alert-zone">{alert.zone_id}</div>
              <span
                className="alert-severity"
                style={{
                  backgroundColor: `${SEVERITY_COLORS[alert.severity]}20`,
                  color: SEVERITY_COLORS[alert.severity],
                }}
              >
                {SEVERITY_LABELS[alert.severity]}
              </span>
            </div>
            <div className="alert-pipe">{alert.pipe_segment}</div>
            <div className="alert-details">
              <span>Yo'qotish: {alert.loss_percent}%</span>
              <span>{alert.estimated_loss_kw} kW</span>
            </div>
            <div className="alert-description">{alert.description}</div>
          </div>
        ))}
        {data.alerts.length === 0 && (
          <div className="no-alerts">Hozircha ogohlantirish yo'q</div>
        )}
      </div>
    </div>
  );
}
