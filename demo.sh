#!/bin/bash

# EcoWatch Mumbai Demo Script
# Installs requirements, runs app, and executes acceptance tests

set -e

echo "🌍 EcoWatch Mumbai - Demo Script"
echo "================================="

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Install requirements
echo "📦 Installing requirements..."
pip install -r requirements.txt

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p db data static/css static/js static/images templates models

# Start the application in background
echo "🚀 Starting EcoWatch Mumbai application..."
python app.py &
APP_PID=$!

# Wait for app to start
echo "⏳ Waiting for application to start..."
sleep 5

# Function to cleanup on exit
cleanup() {
    echo "🧹 Cleaning up..."
    kill $APP_PID 2>/dev/null || true
    wait $APP_PID 2>/dev/null || true
}
trap cleanup EXIT

# Check if app is running
if ! curl -s http://localhost:8000/api/v1/summary > /dev/null; then
    echo "❌ Application failed to start"
    exit 1
fi

echo "✅ Application started successfully!"
echo ""

# Run acceptance tests
echo "🧪 Running Acceptance Tests"
echo "============================"

# Test 1: API Summary
echo "Test 1: API Summary endpoint"
SUMMARY_RESPONSE=$(curl -s http://localhost:8000/api/v1/summary)
if echo "$SUMMARY_RESPONSE" | grep -q "city_aqi"; then
    echo "✅ Summary endpoint working"
else
    echo "❌ Summary endpoint failed"
    echo "Response: $SUMMARY_RESPONSE"
    exit 1
fi

# Test 2: Air Quality Forecast
echo "Test 2: Air quality forecast endpoint"
FORECAST_RESPONSE=$(curl -s "http://localhost:8000/api/v1/forecast/air?lat=19.0760&lon=72.8777&horizon=24")
if echo "$FORECAST_RESPONSE" | grep -q "hourly_forecast"; then
    echo "✅ Air forecast endpoint working"
else
    echo "❌ Air forecast endpoint failed"
    echo "Response: $FORECAST_RESPONSE"
    exit 1
fi

# Test 3: Citizen Report Submission
echo "Test 3: Citizen report submission"
REPORT_DATA='{"lat": 19.0760, "lon": 72.8777, "category": "air_quality", "description": "Test report from demo script"}'
REPORT_RESPONSE=$(curl -s -X POST -H "Content-Type: application/json" -d "$REPORT_DATA" http://localhost:8000/api/v1/reports)
if echo "$REPORT_RESPONSE" | grep -q "created"; then
    echo "✅ Report submission working"
else
    echo "❌ Report submission failed"
    echo "Response: $REPORT_RESPONSE"
    exit 1
fi

# Test 4: Waste Hotspots
echo "Test 4: Waste hotspots endpoint"
WASTE_RESPONSE=$(curl -s http://localhost:8000/api/v1/waste/hotspots)
if echo "$WASTE_RESPONSE" | grep -q "hotspots"; then
    echo "✅ Waste hotspots endpoint working"
else
    echo "❌ Waste hotspots endpoint failed"
    echo "Response: $WASTE_RESPONSE"
    exit 1
fi

# Test 5: Flood Nowcast
echo "Test 5: Flood nowcast endpoint"
FLOOD_RESPONSE=$(curl -s "http://localhost:8000/api/v1/nowcast/flood?bbox=72.8,19.0,72.9,19.1")
if echo "$FLOOD_RESPONSE" | grep -q "inundation_grid"; then
    echo "✅ Flood nowcast endpoint working"
else
    echo "❌ Flood nowcast endpoint failed"
    echo "Response: $FLOOD_RESPONSE"
    exit 1
fi

echo ""
echo "🎉 All Acceptance Tests Passed!"
echo "==============================="
echo ""
echo "📊 Application is running at: http://localhost:8000/"
echo "🗺️  Interactive map: http://localhost:8000/map"
echo "📝 Submit reports: http://localhost:8000/report"
echo "⚙️  Admin console: http://localhost:8000/admin"
echo ""
echo "🔗 API Endpoints:"
echo "   • Summary: http://localhost:8000/api/v1/summary"
echo "   • Sensors: http://localhost:8000/api/v1/sensors"
echo "   • Air Forecast: http://localhost:8000/api/v1/forecast/air?lat=19.0760&lon=72.8777"
echo "   • Flood Nowcast: http://localhost:8000/api/v1/nowcast/flood?bbox=72.8,19.0,72.9,19.1"
echo "   • Waste Hotspots: http://localhost:8000/api/v1/waste/hotspots"
echo "   • Reports: http://localhost:8000/api/v1/reports"
echo ""
echo "Press Ctrl+C to stop the application"

# Keep the script running
wait $APP_PID
