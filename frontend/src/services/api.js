const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

async function fetchAPI(endpoint) {
  const response = await fetch(`${API_BASE}${endpoint}`);
  if (!response.ok) {
    throw new Error(`API error: ${response.status}`);
  }
  return response.json();
}

export const api = {
  getDashboard: () => fetchAPI('/dashboard'),
  getZones: () => fetchAPI('/zones'),
  getZoneDetail: (zoneId) => fetchAPI(`/zones/${zoneId}`),
  getSensors: (zoneId) => fetchAPI(`/sensors${zoneId ? `?zone_id=${zoneId}` : ''}`),
  getPredictions: (hours = 24, zoneId) =>
    fetchAPI(`/predictions?hours=${hours}${zoneId ? `&zone_id=${zoneId}` : ''}`),
  getHeatLoss: (zoneId) => fetchAPI(`/heat-loss${zoneId ? `?zone_id=${zoneId}` : ''}`),
  getSmartGrid: () => fetchAPI('/smart-grid'),
  getAnalytics: (period = 'today') => fetchAPI(`/analytics?period=${period}`),
  getWeather: () => fetchAPI('/weather'),
};
