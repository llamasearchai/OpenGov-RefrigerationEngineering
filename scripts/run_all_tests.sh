#!/bin/bash
set -e

echo "[TEST] Running OpenGov-RefrigerationEngineering complete test suite"
echo "=================================================================="

cd "$(dirname "$0")/.."

if [ ! -d ".venv" ]; then
    echo "[ERROR] Virtual environment not found. Run 'make install' first."
    exit 1
fi

echo ""
echo "[STEP 1] Running unit tests with coverage"
echo "------------------------------------------"
.venv/bin/pytest -v --cov=open_gov_refrigeration --cov-report=term-missing

echo ""
echo "[STEP 2] Running linter checks"
echo "-------------------------------"
.venv/bin/ruff check . || echo "[WARNING] Linter found issues"

echo ""
echo "[STEP 3] Running type checks"
echo "----------------------------"
.venv/bin/mypy src || echo "[WARNING] Type checker found issues"

echo ""
echo "[STEP 4] Testing CLI commands"
echo "-----------------------------"
echo "Testing list-states..."
.venv/bin/opengov-refrigeration list-states

echo ""
echo "Testing psychrometrics..."
.venv/bin/opengov-refrigeration psychro --T 25 --RH 0.5

echo ""
echo "Testing compressor..."
.venv/bin/opengov-refrigeration compressor --Q 120 --Te -10 --Tc 35 --ref NH3 --eta 0.45

echo ""
echo "Testing envelope load..."
.venv/bin/opengov-refrigeration load-envelope --Uwall 0.3 --Awall 500 --Uroof 0.2 --Aroof 300 --Tin -10 --Tout 35

echo ""
echo "[SUCCESS] All tests completed successfully!"
echo "==========================================="
