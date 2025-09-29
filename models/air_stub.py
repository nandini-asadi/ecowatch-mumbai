"""
Air Quality Forecast Stub Model
Deterministic forecast for demonstration purposes.
In production, replace with real ML model (Random Forest, CNN, etc.)
"""

import math
from datetime import datetime, timedelta
from typing import Dict, List

def predict_air_forecast(lat: float, lon: float, horizon: int = 24) -> Dict:
    """
    Predict air quality forecast for given location and time horizon.
    
    Args:
        lat: Latitude
        lon: Longitude  
        horizon: Forecast horizon in hours (default 24)
    
    Returns:
        Dictionary with hourly PM2.5 predictions, confidence intervals, and exceedance probability
    
    Production Notes:
    - Replace with trained Random Forest or CNN model
    - Input features: meteorological data, satellite imagery, historical AQI
    - Use ensemble methods for uncertainty quantification
    - Integrate real-time sensor data for model calibration
    """
    
    # Simulate base AQI based on location (higher in industrial areas)
    base_aqi = 85 + (lat - 19.0) * 10 + (lon - 72.8) * 5
    
    # Generate hourly forecast
    forecasts = []
    current_time = datetime.now()
    
    for hour in range(horizon):
        # Simulate diurnal pattern (higher during rush hours)
        time_factor = 1.0 + 0.3 * math.sin((hour + 6) * math.pi / 12)
        
        # Add some randomness
        noise = math.sin(hour * 0.7) * 10
        
        pm25 = max(20, base_aqi * time_factor + noise)
        
        # Calculate confidence intervals (p10, p90)
        p10 = pm25 * 0.8
        p90 = pm25 * 1.2
        
        forecasts.append({
            "timestamp": (current_time + timedelta(hours=hour)).isoformat(),
            "pm25": round(pm25, 1),
            "p10": round(p10, 1),
            "p90": round(p90, 1),
            "aqi_category": get_aqi_category(pm25)
        })
    
    # Calculate 24-hour exceedance probability (PM2.5 > 60 µg/m³)
    exceed_count = sum(1 for f in forecasts if f["pm25"] > 60)
    exceed_prob_24h = exceed_count / len(forecasts)
    
    return {
        "location": {"lat": lat, "lon": lon},
        "forecast_horizon_hours": horizon,
        "hourly_forecast": forecasts,
        "exceed_prob_24h": round(exceed_prob_24h, 2),
        "model_info": {
            "type": "stub_deterministic",
            "version": "1.0.0",
            "note": "Replace with production ML model"
        }
    }

def get_aqi_category(pm25: float) -> str:
    """Convert PM2.5 to AQI category"""
    if pm25 <= 30:
        return "Good"
    elif pm25 <= 60:
        return "Satisfactory"
    elif pm25 <= 90:
        return "Moderate"
    elif pm25 <= 120:
        return "Poor"
    elif pm25 <= 250:
        return "Very Poor"
    else:
        return "Severe"
