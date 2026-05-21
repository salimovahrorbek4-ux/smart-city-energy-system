# Smart City Energy System

**Aqlli Shahar Energiya Tizimi — O'zbekiston**

AI bilan boshqariladigan district heating tizimi. Toshkent shahri uchun aqlli isitish, smart grid va IoT monitoring platformasi.

## Arxitektura

```
Uylar sensorlari (IoT)
        ↓
  Smart Meter + IoT
        ↓
  Markaziy AI Server (FastAPI)
        ↓
  Issiqlikni optimal boshqarish
        ↓
  Nasoslar / Klapanlar / Stansiyalar
```

## Asosiy xususiyatlar

### 1. AI Predictive Heating (Bashorat qiluvchi isitish)
- Ob-havo ma'lumotlari asosida issiqlik talabini bashorat qilish
- 24-72 soat oldin tayyorgarlik
- Energiya 20-40% tejash

### 2. Zona boshqaruvi
- Toshkentning 11 tumani alohida boshqariladi
- Har bir zona uchun nasos tezligi va klapan holati optimal
- Real vaqtda monitoring

### 3. Issiqlik yo'qotilishini aniqlash
- ML-based anomaly detection
- Quvurlardagi sizib chiqishni topish
- Bosim va harorat anomaliyalari

### 4. Smart Grid
- Quyosh, shamol, gaz, atom, heat pump integratsiyasi
- Termal akkumulyator boshqaruvi
- CO₂ emissiyani kamaytirish

### 5. IoT sensorlar monitoring
- 66+ sensor (harorat, bosim, oqim, namlik)
- Real vaqtda ma'lumotlar
- Anomaliya aniqlash

### 6. Energiya analitikasi
- Kunlik/haftalik/oylik hisobotlar
- Tejash statistikasi
- CO₂ kamaytirish ko'rsatkichlari

## Texnologiyalar

| Komponent | Texnologiya |
|-----------|-------------|
| Backend | FastAPI, Python 3.12 |
| Frontend | React 19, Vite, Recharts |
| AI/ML | scikit-learn, NumPy |
| Ob-havo | Open-Meteo API (bepul) |
| IoT | Simulyator (real vaqtda) |
| Deploy | Docker, Docker Compose |

## Ishga tushirish

### Docker bilan (tavsiya etiladi)

```bash
docker compose up --build
```

Frontend: http://localhost:3000
Backend API: http://localhost:8000
API docs: http://localhost:8000/docs

### Manual ishga tushirish

**Backend:**
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e .
uvicorn app.main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

| Endpoint | Tavsif |
|----------|--------|
| `GET /api/dashboard` | Boshqaruv paneli umumiy ma'lumotlari |
| `GET /api/zones` | Barcha isitish zonalari holati |
| `GET /api/zones/{zone_id}` | Zona batafsil ma'lumoti |
| `GET /api/sensors` | IoT sensor o'qishlari |
| `GET /api/predictions` | AI issiqlik talabi bashorati |
| `GET /api/heat-loss` | Issiqlik yo'qotilishi ogohlantirishlari |
| `GET /api/smart-grid` | Smart grid holati |
| `GET /api/analytics` | Energiya analitikasi |
| `GET /api/weather` | Toshkent ob-havo ma'lumotlari |

## Kelajakdagi rejalar

1. **Real IoT integratsiya** — MQTT/LoRaWAN sensorlar
2. **Deep Learning modellari** — LSTM/Transformer bashorat
3. **Mobil ilova** — React Native
4. **Blockchain** — energiya savdosi
5. **Digital Twin** — 3D shahar modeli

## Loyiha tuzilishi

```
smart-city-energy-system/
├── backend/
│   ├── app/
│   │   ├── api/routes.py        # API endpointlar
│   │   ├── core/config.py       # Sozlamalar
│   │   ├── core/database.py     # Database
│   │   ├── models/schemas.py    # Pydantic modellar
│   │   ├── services/
│   │   │   ├── ai_engine.py     # AI modellari
│   │   │   ├── weather_service.py # Ob-havo xizmati
│   │   │   └── simulator.py     # IoT simulyator
│   │   └── main.py              # FastAPI app
│   ├── Dockerfile
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Dashboard.jsx    # Boshqaruv paneli
│   │   │   ├── ZoneMap.jsx      # Zona boshqaruvi
│   │   │   ├── Predictions.jsx  # AI bashorat
│   │   │   ├── HeatLoss.jsx     # Issiqlik yo'qotish
│   │   │   ├── SmartGrid.jsx    # Smart grid
│   │   │   ├── Analytics.jsx    # Analitika
│   │   │   └── Sensors.jsx      # IoT sensorlar
│   │   ├── services/api.js      # API client
│   │   ├── hooks/useApi.js      # React hook
│   │   ├── App.jsx              # Asosiy komponent
│   │   └── App.css              # Stillar
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml
└── README.md
```

## Litsenziya

MIT

---

**O'zbekiston uchun aqlli energiya kelajagi!**
