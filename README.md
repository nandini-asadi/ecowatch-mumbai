# EcoWatch Mumbai - AI-Enabled Environmental Monitoring Prototype

A monolithic FastAPI prototype demonstrating AI-enabled environmental monitoring for Mumbai, featuring air-quality forecasting, flood nowcasting, waste-hotspot detection, and citizen reporting capabilities.

## 🌍 Project Overview

EcoWatch Mumbai is a comprehensive environmental monitoring system that leverages AI and multi-source data to provide real-time insights into Mumbai's environmental conditions. The prototype implements deterministic model stubs that demonstrate where production ML models would integrate.

**Citation**: The prototype uses multi-source data modalities and algorithm categories (RF, CNN, clustering, SVM) as described in Bhattarai et al., 'AI in Environmental Monitoring and Conservation' (Nanotechnology Perceptions, 2024).

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Web Browser   │◄──►│   FastAPI App    │◄──►│   SQLite DB     │
│                 │    │                  │    │                 │
│ • Dashboard     │    │ • HTML Routes    │    │ • Reports       │
│ • Map View      │    │ • API Endpoints  │    │ • Tasks         │
│ • Report Form   │    │ • Static Files   │    │ • Sensor Data   │
│ • Admin Panel   │    │                  │    │                 │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                │
                       ┌────────▼────────┐
                       │   AI Model      │
                       │   Stubs         │
                       │                 │
                       │ • Air Forecast  │
                       │ • Flood Nowcast │
                       │ • Waste Detect  │
                       └─────────────────┘
```

## 🚀 Quick Start

### Option 1: Python (Recommended for Development)

```bash
# Clone and navigate to project
cd ecowatch-mumbai

# Install dependencies
pip install -r requirements.txt

# Run the demo script (installs, starts app, runs tests)
./demo.sh
```

### Option 2: Docker

```bash
# Build and run with Docker Compose
docker-compose up --build

# Or build and run manually
docker build -t ecowatch-mumbai .
docker run -p 8000:8000 -v $(pwd)/data:/app/data ecowatch-mumbai
```

### Option 3: Deploy to Railway (Free)

```bash
# 1. Push to GitHub
git add . && git commit -m "Deploy EcoWatch Mumbai"
git push origin main

# 2. Go to railway.app and connect your GitHub repo
# 3. Your app will be live at: https://your-app.railway.app
```

### Access the Application

- **Dashboard**: http://localhost:8000/
- **Interactive Map**: http://localhost:8000/map
- **Report Form**: http://localhost:8000/report
- **Admin Console**: http://localhost:8000/admin

## 📊 Features

### 1. Enhanced Dashboard
- **Real-time Metrics**: City AQI, flood alerts, waste hotspots, system health
- **Comprehensive Analytics**: 6 interactive charts with different visualization types:
  - **AQI Trend**: 48-hour PM2.5 forecast (Line Chart)
  - **Sensor Status**: Active/maintenance distribution (Doughnut Chart)  
  - **Flood Risk**: Alert level distribution (Bar Chart)
  - **Waste Urgency**: Priority level breakdown (Polar Area Chart)
  - **Report Categories**: Citizen report types (Horizontal Bar Chart)
  - **Environmental Index**: Multi-dimensional quality radar (Radar Chart)

### 2. Air Quality Forecasting
- **Endpoint**: `GET /api/v1/forecast/air?lat={}&lon={}&horizon=24`
- **Model Stub**: `models/air_stub.py`
- **Production**: Replace with Random Forest or CNN model using meteorological data, satellite imagery, and historical AQI

### 2. Flood Nowcasting
- **Endpoint**: `GET /api/v1/nowcast/flood?bbox=minlon,minlat,maxlon,maxlat`
- **Model Stub**: `models/flood_stub.py`
- **Production**: Replace with CNN model using Sentinel-1 SAR imagery, rainfall radar, and DEM data

### 3. Waste Hotspot Detection
- **Endpoint**: `GET /api/v1/waste/hotspots`
- **Model Stub**: `models/waste_stub.py`
- **Production**: Replace with clustering algorithms (DBSCAN, K-means) and SVM classification on drone imagery

### 4. Citizen Reporting
- **Endpoints**: `GET/POST /api/v1/reports`
- **Features**: Location-based reporting, photo uploads, status tracking
- **Integration**: Reports feed into AI models for validation and prioritization

## 🔌 API Endpoints

### Core Data Endpoints

```bash
# System summary
curl http://localhost:8000/api/v1/summary

# All sensor data
curl http://localhost:8000/api/v1/sensors

# Air quality forecast (24-hour)
curl "http://localhost:8000/api/v1/forecast/air?lat=19.0760&lon=72.8777&horizon=24"

# Flood nowcast for bounding box
curl "http://localhost:8000/api/v1/nowcast/flood?bbox=72.8,19.0,72.9,19.1"

# Waste hotspots
curl http://localhost:8000/api/v1/waste/hotspots

# Citizen reports
curl http://localhost:8000/api/v1/reports
```

### Report Submission

```bash
# Submit new report
curl -X POST -H "Content-Type: application/json" \
  -d '{
    "lat": 19.0760,
    "lon": 72.8777,
    "category": "air_quality",
    "description": "Heavy smoke from construction site"
  }' \
  http://localhost:8000/api/v1/reports
```

### Task Management

```bash
# Create task (admin)
curl -X POST -H "Content-Type: application/json" \
  -d '{
    "title": "Investigate air quality report",
    "description": "Follow up on citizen report #123",
    "priority": "high"
  }' \
  http://localhost:8000/api/v1/tasks
```

## 📁 Project Structure

```
ecowatch-mumbai/
├── app.py                     # FastAPI monolith (routes + HTML render)
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Container configuration
├── docker-compose.yml         # Multi-container setup
├── demo.sh                    # Demo script with acceptance tests
├── README.md                  # This file
├── data/                      # Dummy datasets
│   ├── sensors_aqi.json       # AQI sensor network data
│   ├── aqi_timeseries_wardG.csv # 48-hour AQI timeseries
│   ├── flood_sensor_levels.json # Flood monitoring sensors
│   ├── waste_hotspots.json    # Detected waste accumulation sites
│   └── citizen_reports.json   # Historical citizen reports
├── models/                    # AI model stubs
│   ├── air_stub.py           # Air quality forecast (replace with RF/CNN)
│   ├── flood_stub.py         # Flood nowcast (replace with CNN/SVM)
│   └── waste_stub.py         # Waste detection (replace with clustering)
├── templates/                 # Jinja2 HTML templates
│   ├── index.html            # Dashboard home
│   ├── map.html              # Interactive map with Leaflet
│   ├── report_form.html      # Citizen reporting interface
│   └── admin.html            # Admin/operator console
├── static/                    # Frontend assets
│   ├── css/style.css         # Main stylesheet
│   ├── js/                   # JavaScript files
│   └── images/               # Static images
├── db/                       # SQLite database
└── tests/
    └── acceptance_tests.sh   # API validation tests
```

## 🧪 Testing

### Automated Testing

```bash
# Run full demo with acceptance tests
./demo.sh

# Run acceptance tests only (requires running app)
./tests/acceptance_tests.sh
```

### Manual Testing

1. **Dashboard**: Verify AQI tiles, flood alerts, waste count, and 48-hour trend chart
2. **Map**: Check AQI heatmap, flood sensor markers, and waste hotspot indicators
3. **Report Form**: Submit test report with location selection
4. **Admin Panel**: View reports table, create tasks, check system status

## 🔧 Development

### Extending Model Stubs to Production

#### Air Quality Forecasting
```python
# Replace models/air_stub.py with:
from sklearn.ensemble import RandomForestRegressor
import numpy as np

def predict_air_forecast(lat, lon, horizon=24):
    # Load trained model
    model = joblib.load('models/air_quality_rf.pkl')
    
    # Fetch meteorological data
    weather_data = fetch_weather_forecast(lat, lon, horizon)
    
    # Get satellite data
    satellite_data = fetch_satellite_aod(lat, lon)
    
    # Prepare features
    features = prepare_features(weather_data, satellite_data, lat, lon)
    
    # Predict with uncertainty
    predictions = model.predict(features)
    uncertainty = model.predict_std(features)  # For ensemble methods
    
    return format_forecast_response(predictions, uncertainty)
```

#### Flood Nowcasting
```python
# Replace models/flood_stub.py with:
import tensorflow as tf
from sentinel_api import fetch_sar_data

def nowcast_flood(bbox):
    # Load trained CNN model
    model = tf.keras.models.load_model('models/flood_cnn.h5')
    
    # Fetch Sentinel-1 SAR imagery
    sar_image = fetch_sar_data(bbox, date='latest')
    
    # Preprocess imagery
    processed_image = preprocess_sar(sar_image)
    
    # Predict flood probability
    flood_prob = model.predict(processed_image)
    
    # Estimate water depth using DEM
    water_depth = estimate_depth(flood_prob, bbox)
    
    return format_nowcast_response(flood_prob, water_depth, bbox)
```

#### Waste Hotspot Detection
```python
# Replace models/waste_stub.py with:
from sklearn.cluster import DBSCAN
from sklearn.svm import SVC
import cv2

def get_hotspots():
    # Fetch latest drone imagery
    drone_images = fetch_drone_imagery()
    
    # Detect waste using computer vision
    waste_pixels = []
    for image in drone_images:
        # Preprocess image
        processed = preprocess_image(image)
        
        # Classify pixels (waste/no-waste)
        waste_mask = waste_classifier.predict(processed)
        waste_pixels.extend(extract_waste_coordinates(waste_mask, image.geolocation))
    
    # Cluster waste pixels into hotspots
    clustering = DBSCAN(eps=50, min_samples=10)
    clusters = clustering.fit_predict(waste_pixels)
    
    # Calculate hotspot properties
    hotspots = []
    for cluster_id in set(clusters):
        if cluster_id != -1:  # Ignore noise
            cluster_points = waste_pixels[clusters == cluster_id]
            hotspot = calculate_hotspot_properties(cluster_points)
            hotspots.append(hotspot)
    
    return format_hotspots_response(hotspots)
```

### Data Integration

#### Real-time Data Sources
```python
# Replace dummy data loading with real APIs:

# CPCB Air Quality Data
def fetch_cpcb_data():
    response = requests.get('https://api.cpcb.nic.in/aqi/v1/stations')
    return response.json()

# IMD Weather Data
def fetch_imd_weather():
    response = requests.get('https://api.imd.gov.in/weather/v1/mumbai')
    return response.json()

# Sentinel Satellite Data
def fetch_sentinel_data(bbox, date):
    from sentinelsat import SentinelAPI
    api = SentinelAPI(username, password)
    products = api.query(area=bbox, date=date, producttype='SLC')
    return api.download_all(products)
```

### Database Schema Extensions

```sql
-- Add tables for production deployment
CREATE TABLE sensor_readings (
    id INTEGER PRIMARY KEY,
    sensor_id TEXT,
    parameter TEXT,
    value REAL,
    unit TEXT,
    timestamp TEXT,
    quality_flag INTEGER
);

CREATE TABLE model_predictions (
    id INTEGER PRIMARY KEY,
    model_type TEXT,
    location_lat REAL,
    location_lon REAL,
    prediction_data TEXT,
    confidence REAL,
    created_at TEXT
);

CREATE TABLE alert_rules (
    id INTEGER PRIMARY KEY,
    parameter TEXT,
    threshold_value REAL,
    operator TEXT,
    severity TEXT,
    notification_channels TEXT
);
```

## 🔒 Security Considerations

### Production Deployment Checklist

- [ ] Enable HTTPS with SSL certificates
- [ ] Implement authentication and authorization
- [ ] Add rate limiting for API endpoints
- [ ] Validate and sanitize all user inputs
- [ ] Use environment variables for sensitive configuration
- [ ] Enable CORS policies for frontend domains
- [ ] Implement API key management for external integrations
- [ ] Add logging and monitoring for security events

### Environment Variables

```bash
# Production configuration
export DATABASE_URL="postgresql://user:pass@host:port/db"
export SECRET_KEY="your-secret-key"
export CPCB_API_KEY="your-cpcb-api-key"
export SENTINEL_USERNAME="your-sentinel-username"
export SENTINEL_PASSWORD="your-sentinel-password"
export REDIS_URL="redis://localhost:6379"
```

## 📈 Scaling Considerations

### Monolithic vs Microservices

**Current Monolithic Approach:**
- ✅ Simple deployment and development
- ✅ Minimal operational overhead
- ✅ Fast inter-component communication
- ❌ Limited independent scaling
- ❌ Technology stack coupling

**Microservices Migration Path:**
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Frontend  │    │   API Gateway   │    │   Auth Service  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
    ┌────────────────────────────┼────────────────────────────┐
    │                            │                            │
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│ Forecast Service│    │ Nowcast Service │    │ Report Service  │
│ (Air Quality)   │    │ (Flood)         │    │ (Citizen)       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
    │                            │                            │
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   ML Pipeline   │    │   Data Lake     │    │   Notification  │
│   (Training)    │    │   (Storage)     │    │   Service       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🌟 Future Enhancements

### Phase 1: Production ML Models
- [ ] Train Random Forest models on historical AQI data
- [ ] Implement CNN for satellite-based flood detection
- [ ] Deploy clustering algorithms for waste hotspot detection
- [ ] Add model versioning and A/B testing

### Phase 2: Advanced Features
- [ ] Real-time alerting system
- [ ] Mobile application with push notifications
- [ ] Integration with municipal response systems
- [ ] Predictive maintenance for sensor networks

### Phase 3: AI Enhancement
- [ ] Multi-modal fusion (satellite + ground sensors + social media)
- [ ] Reinforcement learning for optimal sensor placement
- [ ] Natural language processing for citizen report analysis
- [ ] Computer vision for automated waste classification

## 📄 License

MIT License - see LICENSE file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📞 Support

For questions and support:
- Create an issue in the GitHub repository
- Review the API documentation at `/docs` (FastAPI auto-generated)
- Check the demo script output for troubleshooting

---

**Note**: This is a prototype implementation using deterministic model stubs. For production deployment, replace model stubs with trained ML models and integrate with real data sources as described in the development section.
