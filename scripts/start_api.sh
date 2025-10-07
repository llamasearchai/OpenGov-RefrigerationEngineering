#!/bin/bash
set -e

echo "[API] Starting OpenGov-RefrigerationEngineering FastAPI server"
echo "=============================================================="

cd "$(dirname "$0")/.."

if [ ! -d ".venv" ]; then
    echo "[ERROR] Virtual environment not found. Run 'make install' first."
    exit 1
fi

echo ""
echo "Starting FastAPI server on http://0.0.0.0:8000"
echo "API documentation available at http://0.0.0.0:8000/docs"
echo "Press Ctrl+C to stop the server"
echo ""

.venv/bin/uvicorn open_gov_refrigeration.api:app --host 0.0.0.0 --port 8000 --reload
