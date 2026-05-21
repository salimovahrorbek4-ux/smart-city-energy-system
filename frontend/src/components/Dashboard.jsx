import {
  Thermometer,
  Zap,
  Leaf,
  AlertTriangle,
  Activity,
  TrendingUp,
  DollarSign,
  Gauge,
} from 'lucide-react';
import { api } from '../services/api';
import { useApi } from '../hooks/useApi';
import StatCard from './StatCard';

export default function Dashboard() {
  const { data, loading, error } = useApi(api.getDashboard, [], 30000);

  if (loading) return <div className="loading">Yuklanmoqda...</div>;
  if (error) return <div className="error">Xatolik: {error}</div>;
  if (!data) return null;

  return (
    <div className="dashboard">
      <h2 className="section-title">Boshqaruv paneli</h2>
      <div className="stats-grid">
        <StatCard
          title="O'rtacha ichki harorat"
          value={data.avg_indoor_temp}
          unit="°C"
          icon={Thermometer}
          color="#ef4444"
          subtitle={`Tashqari: ${data.avg_outdoor_temp}°C`}
        />
        <StatCard
          title="Umumiy issiqlik talabi"
          value={data.total_heat_demand_kw.toLocaleString()}
          unit="kW"
          icon={Zap}
          color="#f59e0b"
          subtitle={`Ishlab chiqarish: ${data.total_generation_kw.toLocaleString()} kW`}
        />
        <StatCard
          title="Energiya tejash"
          value={data.energy_savings_percent}
          unit="%"
          icon={TrendingUp}
          color="#10b981"
          subtitle="AI optimizatsiya natijasi"
        />
        <StatCard
          title="Qayta tiklanuvchi energiya"
          value={data.renewable_energy_percent}
          unit="%"
          icon={Leaf}
          color="#22c55e"
          subtitle={`CO₂ tejalgan: ${data.co2_saved_today_kg.toLocaleString()} kg`}
        />
        <StatCard
          title="Tizim samaradorligi"
          value={data.system_efficiency_percent}
          unit="%"
          icon={Gauge}
          color="#3b82f6"
          subtitle={`${data.active_zones}/${data.total_zones} faol zona`}
        />
        <StatCard
          title="AI aniqlik darajasi"
          value={data.ai_predictions_accuracy}
          unit="%"
          icon={Activity}
          color="#8b5cf6"
          subtitle={`${data.total_sensors} sensor faol`}
        />
        <StatCard
          title="Issiqlik yo'qotish ogohlantirishlari"
          value={data.heat_loss_alerts}
          icon={AlertTriangle}
          color={data.heat_loss_alerts > 5 ? '#ef4444' : '#f59e0b'}
          subtitle="Aniqlangan muammolar"
        />
        <StatCard
          title="Bugungi tejam"
          value={data.cost_savings_today_usd.toLocaleString()}
          unit="$"
          icon={DollarSign}
          color="#10b981"
          subtitle="AI boshqaruv natijasi"
        />
      </div>
    </div>
  );
}
