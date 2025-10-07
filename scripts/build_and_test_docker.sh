#!/bin/bash
set -e

echo "[DOCKER] Building and testing Docker container"
echo "=============================================="

cd "$(dirname "$0")/.."

echo ""
echo "[STEP 1] Building Docker image"
echo "-------------------------------"
docker build -t opengov-refrigeration:latest .

echo ""
echo "[STEP 2] Running container"
echo "--------------------------"
docker-compose up -d

echo ""
echo "[STEP 3] Waiting for container to be healthy"
echo "--------------------------------------------"
sleep 5

echo ""
echo "[STEP 4] Testing health endpoint"
echo "--------------------------------"
curl -s http://localhost:8000/health | jq .

echo ""
echo "[STEP 5] Showing container logs"
echo "-------------------------------"
docker-compose logs

echo ""
echo "[SUCCESS] Docker build and test completed!"
echo ""
echo "To stop the container: docker-compose down"
echo "To view logs: docker-compose logs -f"
