#!/bin/bash

# EcoWatch Mumbai - Acceptance Tests
# Tests core API functionality

set -e

BASE_URL="http://localhost:8000"

echo "🧪 EcoWatch Mumbai - Acceptance Tests"
echo "====================================="

# Test API Summary
echo "Testing API Summary..."
curl -s "$BASE_URL/api/v1/summary" | jq '.' > /dev/null
echo "✅ Summary API working"

# Test Air Forecast
echo "Testing Air Forecast..."
curl -s "$BASE_URL/api/v1/forecast/air?lat=19.0760&lon=72.8777&horizon=24" | jq '.' > /dev/null
echo "✅ Air Forecast API working"

# Test Report Submission
echo "Testing Report Submission..."
curl -s -X POST -H "Content-Type: application/json" \
  -d '{"lat": 19.0760, "lon": 72.8777, "category": "test", "description": "Acceptance test report"}' \
  "$BASE_URL/api/v1/reports" | jq '.' > /dev/null
echo "✅ Report Submission working"

echo ""
echo "🎉 All acceptance tests passed!"
