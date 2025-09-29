"""
Flood Nowcast Stub Model
Deterministic nowcast for demonstration purposes.
In production, replace with real ML model (CNN, SVM, etc.)
"""

import math
from datetime import datetime
from typing import Dict, List

def nowcast_flood(bbox: List[float]) -> Dict:
    """
    Generate flood nowcast for given bounding box.
    
    Args:
        bbox: [minlon, minlat, maxlon, maxlat]
    
    Returns:
        Dictionary with inundation grids, probability, and depth predictions
    
    Production Notes:
    - Replace with trained CNN model using satellite imagery
    - Input: Sentinel-1 SAR, rainfall radar, DEM, drainage network
    - Use SVM for rapid classification of flood/no-flood pixels
    - Integrate real-time water level sensors for validation
    - Apply ensemble methods for uncertainty quantification
    """
    
    minlon, minlat, maxlon, maxlat = bbox
    
    # Generate grid points (simplified 5x5 grid)
    grid_size = 5
    lon_step = (maxlon - minlon) / grid_size
    lat_step = (maxlat - minlat) / grid_size
    
    inundation_grid = []
    
    for i in range(grid_size):
        for j in range(grid_size):
            lon = minlon + j * lon_step
            lat = minlat + i * lat_step
            
            # Simulate flood probability based on location
            # Higher probability near water bodies (lower elevation simulation)
            distance_factor = math.sqrt((lon - (minlon + maxlon)/2)**2 + (lat - (minlat + maxlat)/2)**2)
            base_prob = max(0.1, 0.8 - distance_factor * 2)
            
            # Add some spatial variation
            spatial_noise = 0.2 * math.sin(lon * 50) * math.cos(lat * 50)
            flood_prob = max(0.0, min(1.0, base_prob + spatial_noise))
            
            # Estimate water depth (0-3 meters)
            water_depth = flood_prob * 3.0 if flood_prob > 0.3 else 0.0
            
            inundation_grid.append({
                "lat": round(lat, 6),
                "lon": round(lon, 6),
                "flood_probability": round(flood_prob, 3),
                "water_depth_m": round(water_depth, 2),
                "confidence": round(0.7 + 0.2 * flood_prob, 2)
            })
    
    # Calculate summary statistics
    avg_prob = sum(p["flood_probability"] for p in inundation_grid) / len(inundation_grid)
    max_depth = max(p["water_depth_m"] for p in inundation_grid)
    affected_area_pct = sum(1 for p in inundation_grid if p["flood_probability"] > 0.5) / len(inundation_grid) * 100
    
    return {
        "bbox": bbox,
        "nowcast_time": datetime.now().isoformat(),
        "grid_resolution": f"{grid_size}x{grid_size}",
        "inundation_grid": inundation_grid,
        "summary": {
            "average_flood_probability": round(avg_prob, 3),
            "max_water_depth_m": round(max_depth, 2),
            "affected_area_percent": round(affected_area_pct, 1),
            "alert_level": get_alert_level(avg_prob, max_depth)
        },
        "model_info": {
            "type": "stub_deterministic",
            "version": "1.0.0",
            "note": "Replace with production CNN/SVM model using satellite imagery"
        }
    }

def get_alert_level(avg_prob: float, max_depth: float) -> str:
    """Determine alert level based on flood probability and depth"""
    if avg_prob > 0.7 or max_depth > 2.0:
        return "High"
    elif avg_prob > 0.4 or max_depth > 1.0:
        return "Medium"
    elif avg_prob > 0.2 or max_depth > 0.5:
        return "Low"
    else:
        return "None"
