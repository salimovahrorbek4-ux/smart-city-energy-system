import { useState } from 'react';
import {
  LayoutDashboard,
  MapPin,
  Brain,
  AlertTriangle,
  Zap,
  BarChart3,
  Radio,
  Menu,
  X,
} from 'lucide-react';
import Dashboard from './components/Dashboard';
import ZoneMap from './components/ZoneMap';
import Predictions from './components/Predictions';
import HeatLoss from './components/HeatLoss';
import SmartGrid from './components/SmartGrid';
import Analytics from './components/Analytics';
import Sensors from './components/Sensors';
import './App.css';

const TABS = [
  { id: 'dashboard', label: 'Boshqaruv paneli', icon: LayoutDashboard },
  { id: 'zones', label: 'Isitish zonalari', icon: MapPin },
  { id: 'predictions', label: 'AI Bashorat', icon: Brain },
  { id: 'heat-loss', label: "Issiqlik yo'qotish", icon: AlertTriangle },
  { id: 'smart-grid', label: 'Smart Grid', icon: Zap },
  { id: 'analytics', label: 'Analitika', icon: BarChart3 },
  { id: 'sensors', label: 'IoT Sensorlar', icon: Radio },
];

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [sidebarOpen, setSidebarOpen] = useState(false);

  const renderContent = () => {
    switch (activeTab) {
      case 'dashboard': return <Dashboard />;
      case 'zones': return <ZoneMap />;
      case 'predictions': return <Predictions />;
      case 'heat-loss': return <HeatLoss />;
      case 'smart-grid': return <SmartGrid />;
      case 'analytics': return <Analytics />;
      case 'sensors': return <Sensors />;
      default: return <Dashboard />;
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <button className="menu-btn" onClick={() => setSidebarOpen(!sidebarOpen)}>
          {sidebarOpen ? <X size={20} /> : <Menu size={20} />}
        </button>
        <div className="app-logo">
          <Zap size={24} className="logo-icon" />
          <div>
            <h1>Smart City Energy System</h1>
            <span className="app-subtitle">Aqlli Shahar Energiya Tizimi — Toshkent</span>
          </div>
        </div>
        <div className="header-status">
          <span className="status-dot" />
          <span>AI faol</span>
        </div>
      </header>

      <div className="app-body">
        <nav className={`sidebar ${sidebarOpen ? 'open' : ''}`}>
          {TABS.map((tab) => {
            const IconComp = tab.icon;
            return (
              <button
                key={tab.id}
                className={`nav-item ${activeTab === tab.id ? 'active' : ''}`}
                onClick={() => {
                  setActiveTab(tab.id);
                  setSidebarOpen(false);
                }}
              >
                <IconComp size={18} />
                <span>{tab.label}</span>
              </button>
            );
          })}
        </nav>
        <main className="content">
          {renderContent()}
        </main>
      </div>
    </div>
  );
}

export default App;
