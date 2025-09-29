#!/usr/bin/env python3
"""
EcoWatch Mumbai - AI-Enabled Environmental Monitoring Prototype
Monolithic FastAPI application with Jinja2 templates
"""

from fastapi import FastAPI, Request, HTTPException, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import sqlite3
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import uvicorn
from pydantic import BaseModel

# Import model stubs
from models.air_stub import predict_air_forecast
from models.flood_stub import nowcast_flood
from models.waste_stub import get_hotspots

app = FastAPI(title="EcoWatch Mumbai", version="1.0.0")

# Static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Database initialization
def init_db():
    """Initialize SQLite database with required tables"""
    conn = sqlite3.connect("db/ecowatch.db")
    cursor = conn.cursor()
    
    # Reports table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            lat REAL NOT NULL,
            lon REAL NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            photo_placeholder TEXT,
            timestamp TEXT NOT NULL,
            status TEXT DEFAULT 'open'
        )
    """)
    
    # Tasks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT DEFAULT 'medium',
            status TEXT DEFAULT 'pending',
            created_at TEXT NOT NULL
        )
    """)
    
    conn.commit()
    conn.close()

# Pydantic models
class ReportCreate(BaseModel):
    user_id: Optional[str] = None
    lat: float
    lon: float
    category: str
    description: str
    photo_placeholder: Optional[str] = None

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: str = "medium"

# Load dummy data
def load_json_data(filename: str) -> Dict:
    """Load JSON data from data directory"""
    try:
        with open(f"data/{filename}", 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

# HTML Routes
@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Dashboard home page"""
    # Load summary data
    sensors = load_json_data("sensors_aqi.json")
    flood_sensors = load_json_data("flood_sensor_levels.json")
    waste_hotspots = load_json_data("waste_hotspots.json")
    
    # Calculate summary stats
    avg_aqi = sum(s.get("current_aqi", 0) for s in sensors.get("sensors", [])) / max(len(sensors.get("sensors", [])), 1)
    flood_alerts = sum(1 for s in flood_sensors.get("sensors", []) if s.get("alert_level", "normal") != "normal")
    waste_count = len(waste_hotspots.get("hotspots", []))
    
    context = {
        "request": request,
        "avg_aqi": round(avg_aqi),
        "flood_alerts": flood_alerts,
        "waste_count": waste_count,
        "data_health": "Good"
    }
    return templates.TemplateResponse("index.html", context)

@app.get("/map", response_class=HTMLResponse)
async def map_view(request: Request):
    """Interactive map page"""
    return templates.TemplateResponse("map.html", {"request": request})

@app.get("/report", response_class=HTMLResponse)
async def report_form(request: Request):
    """Citizen report form"""
    return templates.TemplateResponse("report_form.html", {"request": request})

@app.get("/admin", response_class=HTMLResponse)
async def admin_console(request: Request):
    """Admin/operator console"""
    # Get reports and tasks from database
    conn = sqlite3.connect("db/ecowatch.db")
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM reports ORDER BY timestamp DESC")
    reports = [dict(zip([col[0] for col in cursor.description], row)) for row in cursor.fetchall()]
    
    cursor.execute("SELECT * FROM tasks ORDER BY created_at DESC")
    tasks = [dict(zip([col[0] for col in cursor.description], row)) for row in cursor.fetchall()]
    
    conn.close()
    
    return templates.TemplateResponse("admin.html", {
        "request": request,
        "reports": reports,
        "tasks": tasks
    })

# API Routes
@app.get("/api/v1/summary")
async def get_summary():
    """Get system summary"""
    sensors = load_json_data("sensors_aqi.json")
    flood_sensors = load_json_data("flood_sensor_levels.json")
    waste_hotspots = load_json_data("waste_hotspots.json")
    
    avg_aqi = sum(s.get("current_aqi", 0) for s in sensors.get("sensors", [])) / max(len(sensors.get("sensors", [])), 1)
    flood_alerts = sum(1 for s in flood_sensors.get("sensors", []) if s.get("alert_level", "normal") != "normal")
    
    return {
        "city_aqi": round(avg_aqi),
        "aqi_status": "Moderate" if avg_aqi < 100 else "Unhealthy",
        "active_flood_alerts": flood_alerts,
        "waste_hotspots_count": len(waste_hotspots.get("hotspots", [])),
        "data_health": "Good",
        "last_updated": datetime.now().isoformat()
    }

@app.get("/api/v1/sensors")
async def get_sensors():
    """Get all sensor data"""
    sensors = load_json_data("sensors_aqi.json")
    flood_sensors = load_json_data("flood_sensor_levels.json")
    
    return {
        "aqi_sensors": sensors.get("sensors", []),
        "flood_sensors": flood_sensors.get("sensors", [])
    }

@app.get("/api/v1/forecast/air")
async def get_air_forecast(lat: float, lon: float, horizon: int = 24):
    """Get air quality forecast"""
    # Use stub model - in production, replace with real ML model
    forecast = predict_air_forecast(lat, lon, horizon)
    return forecast

@app.get("/api/v1/nowcast/flood")
async def get_flood_nowcast(bbox: str):
    """Get flood nowcast for bounding box"""
    try:
        # Parse bbox: minlon,minlat,maxlon,maxlat
        coords = [float(x) for x in bbox.split(',')]
        if len(coords) != 4:
            raise ValueError("Invalid bbox format")
        
        # Use stub model - in production, replace with real ML model
        nowcast = nowcast_flood(coords)
        return nowcast
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid bbox format. Use: minlon,minlat,maxlon,maxlat")

@app.get("/api/v1/waste/hotspots")
async def get_waste_hotspots():
    """Get waste hotspots"""
    # Use stub model - in production, replace with real ML model
    hotspots = get_hotspots()
    return hotspots

@app.get("/api/v1/reports")
async def get_reports():
    """Get all citizen reports"""
    conn = sqlite3.connect("db/ecowatch.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM reports ORDER BY timestamp DESC")
    reports = [dict(zip([col[0] for col in cursor.description], row)) for row in cursor.fetchall()]
    conn.close()
    return {"reports": reports}

@app.post("/api/v1/reports")
async def create_report(report: ReportCreate):
    """Create new citizen report"""
    conn = sqlite3.connect("db/ecowatch.db")
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO reports (user_id, lat, lon, category, description, photo_placeholder, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        report.user_id,
        report.lat,
        report.lon,
        report.category,
        report.description,
        report.photo_placeholder,
        datetime.now().isoformat()
    ))
    
    report_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return {"id": report_id, "status": "created", "message": "Report submitted successfully"}

@app.post("/api/v1/tasks")
async def create_task(task: TaskCreate):
    """Create new task from admin UI"""
    conn = sqlite3.connect("db/ecowatch.db")
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO tasks (title, description, priority, created_at)
        VALUES (?, ?, ?, ?)
    """, (
        task.title,
        task.description,
        task.priority,
        datetime.now().isoformat()
    ))
    
    task_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return {"id": task_id, "status": "created", "message": "Task created successfully"}

# Form submission endpoints
@app.post("/submit-report", response_class=HTMLResponse)
async def submit_report_form(
    request: Request,
    category: str = Form(...),
    description: str = Form(...),
    lat: float = Form(...),
    lon: float = Form(...)
):
    """Handle form submission for reports"""
    report = ReportCreate(
        lat=lat,
        lon=lon,
        category=category,
        description=description
    )
    
    result = await create_report(report)
    
    # Redirect back to form with success message
    return templates.TemplateResponse("report_form.html", {
        "request": request,
        "success": True,
        "message": "Report submitted successfully!"
    })

if __name__ == "__main__":
    # Ensure directories exist
    os.makedirs("db", exist_ok=True)
    os.makedirs("data", exist_ok=True)
    os.makedirs("static/css", exist_ok=True)
    os.makedirs("static/js", exist_ok=True)
    os.makedirs("static/images", exist_ok=True)
    os.makedirs("templates", exist_ok=True)
    os.makedirs("models", exist_ok=True)
    
    # Initialize database
    init_db()
    
    # Get port from environment variable (for deployment)
    port = int(os.environ.get("PORT", 8000))
    
    # Run the application
    uvicorn.run(app, host="0.0.0.0", port=port)
