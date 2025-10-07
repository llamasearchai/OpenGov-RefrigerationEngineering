#!/bin/bash
set -e

echo "[API TEST] Testing FastAPI endpoints"
echo "====================================="

BASE_URL="http://localhost:8000"

echo ""
echo "[TEST] Health check"
curl -s "$BASE_URL/health" | jq .

echo ""
echo "[TEST] List states"
curl -s "$BASE_URL/states" | jq .

echo ""
echo "[TEST] Get California state info"
curl -s "$BASE_URL/states/CA" | jq .

echo ""
echo "[TEST] Psychrometrics calculation"
curl -s -X POST "$BASE_URL/psychro" \
  -H "Content-Type: application/json" \
  -d '{"T_c": 25.0, "RH": 0.5}' | jq .

echo ""
echo "[TEST] Envelope load calculation"
curl -s -X POST "$BASE_URL/load/envelope" \
  -H "Content-Type: application/json" \
  -d '{"U_wall": 0.3, "A_wall": 200.0, "U_roof": 0.2, "A_roof": 100.0, "Tin": -10.0, "Tout": 35.0}' | jq .

echo ""
echo "[TEST] Compressor calculation"
curl -s -X POST "$BASE_URL/compressor" \
  -H "Content-Type: application/json" \
  -d '{"Q_evap_kW": 100.0, "T_evap_C": -10.0, "T_cond_C": 35.0, "refrigerant": "NH3", "eta_carnot": 0.4}' | jq .

echo ""
echo "[SUCCESS] All API endpoint tests completed!"
