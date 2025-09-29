"""
Waste Hotspot Detection Stub Model
Deterministic detection for demonstration purposes.
In production, replace with real ML model (clustering, SVM, etc.)
"""

import math
from datetime import datetime, timedelta
from typing import Dict, List

def get_hotspots() -> Dict:
    """
    Get current waste hotspots with urgency and image paths.
    
    Returns:
        Dictionary with hotspot locations, urgency levels, and metadata
    
    Production Notes:
    - Replace with clustering algorithms (DBSCAN, K-means) on drone imagery
    - Input: High-resolution RGB images, citizen reports, historical data
    - Use SVM for waste/no-waste classification
    - Apply computer vision for waste volume estimation
    - Integrate real-time citizen reporting for validation
    """
    
    # Simulate hotspots across Mumbai
    hotspots = [
        {
            "id": "WH001",
            "lat": 19.0760,
            "lon": 72.8777,
            "location_name": "Dharavi Main Road",
            "urgency": "high",
            "waste_volume_m3": 45.2,
            "waste_types": ["plastic", "organic", "metal"],
            "confidence": 0.89,
            "last_updated": (datetime.now() - timedelta(hours=2)).isoformat(),
            "image_path": "/static/images/waste_hotspot_001.jpg",
            "estimated_cleanup_hours": 8
        },
        {
            "id": "WH002", 
            "lat": 19.0330,
            "lon": 72.8570,
            "location_name": "Worli Seaface",
            "urgency": "medium",
            "waste_volume_m3": 23.7,
            "waste_types": ["plastic", "paper"],
            "confidence": 0.76,
            "last_updated": (datetime.now() - timedelta(hours=4)).isoformat(),
            "image_path": "/static/images/waste_hotspot_002.jpg",
            "estimated_cleanup_hours": 4
        },
        {
            "id": "WH003",
            "lat": 19.1136,
            "lon": 72.8697,
            "location_name": "Bandra Kurla Complex",
            "urgency": "low",
            "waste_volume_m3": 12.1,
            "waste_types": ["paper", "organic"],
            "confidence": 0.82,
            "last_updated": (datetime.now() - timedelta(hours=1)).isoformat(),
            "image_path": "/static/images/waste_hotspot_003.jpg",
            "estimated_cleanup_hours": 2
        },
        {
            "id": "WH004",
            "lat": 19.0896,
            "lon": 72.8656,
            "location_name": "Mahim Creek",
            "urgency": "high",
            "waste_volume_m3": 67.8,
            "waste_types": ["plastic", "organic", "textile", "metal"],
            "confidence": 0.91,
            "last_updated": (datetime.now() - timedelta(minutes=30)).isoformat(),
            "image_path": "/static/images/waste_hotspot_004.jpg",
            "estimated_cleanup_hours": 12
        },
        {
            "id": "WH005",
            "lat": 19.0176,
            "lon": 72.8562,
            "location_name": "Colaba Market Area",
            "urgency": "medium",
            "waste_volume_m3": 31.4,
            "waste_types": ["organic", "plastic", "paper"],
            "confidence": 0.73,
            "last_updated": (datetime.now() - timedelta(hours=3)).isoformat(),
            "image_path": "/static/images/waste_hotspot_005.jpg",
            "estimated_cleanup_hours": 5
        }
    ]
    
    # Calculate summary statistics
    total_volume = sum(h["waste_volume_m3"] for h in hotspots)
    high_urgency_count = sum(1 for h in hotspots if h["urgency"] == "high")
    avg_confidence = sum(h["confidence"] for h in hotspots) / len(hotspots)
    total_cleanup_hours = sum(h["estimated_cleanup_hours"] for h in hotspots)
    
    return {
        "hotspots": hotspots,
        "summary": {
            "total_hotspots": len(hotspots),
            "high_urgency_count": high_urgency_count,
            "total_waste_volume_m3": round(total_volume, 1),
            "average_confidence": round(avg_confidence, 2),
            "estimated_total_cleanup_hours": total_cleanup_hours
        },
        "detection_time": datetime.now().isoformat(),
        "model_info": {
            "type": "stub_deterministic",
            "version": "1.0.0",
            "algorithms": ["clustering_simulation", "volume_estimation"],
            "note": "Replace with production clustering/SVM model using drone imagery"
        }
    }

def get_urgency_color(urgency: str) -> str:
    """Get color code for urgency level"""
    colors = {
        "high": "#ff4444",
        "medium": "#ffaa00", 
        "low": "#44ff44"
    }
    return colors.get(urgency, "#888888")
