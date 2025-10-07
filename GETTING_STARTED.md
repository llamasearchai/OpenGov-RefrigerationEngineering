# Getting Started with OpenGov-RefrigerationEngineering

## Quick Start Guide

This guide will get you up and running with OpenGov-RefrigerationEngineering in under 5 minutes.

---

## Installation (Choose One Method)

### Option 1: Standard Python (Recommended)

```bash
# Navigate to project directory
cd /Users/o11/OpenGov-RefrigerationEngineering

# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows

# Install package
pip install -e .

# Install dependencies
pip install -r requirements.txt

# Verify installation
opengov-refrigeration --help
```

### Option 2: One-Command Install with Make

```bash
cd /Users/o11/OpenGov-RefrigerationEngineering
make install
make test
```

### Option 3: Docker (No Python Required)

```bash
cd /Users/o11/OpenGov-RefrigerationEngineering
docker-compose up -d
curl http://localhost:8000/health
```

---

## Your First Calculation

### Using the CLI

```bash
# Calculate psychrometric properties
opengov-refrigeration psychro --T 25 --RH 0.5
```

**Result:**
```
╭─────────────────────────────── Psychrometrics ───────────────────────────────╮
│ w = 0.00988 kg/kg                                                            │
│ h = 50.31 kJ/kg                                                              │
│ T_dp = 13.86 C                                                               │
╰──────────────────────────────────────────────────────────────────────────────╯
```

### Using the API

```bash
# Start the server (in one terminal)
uvicorn open_gov_refrigeration.api:app --reload

# Make a request (in another terminal)
curl -X POST http://localhost:8000/psychro \
  -H "Content-Type: application/json" \
  -d '{"T_c": 25.0, "RH": 0.5}'
```

**Result:**
```json
{
  "w": 0.00988,
  "h": 50.31,
  "Tdp": 13.86
}
```

### Using Python Code

```python
from open_gov_refrigeration.psychro import humidity_ratio, enthalpy_kj_per_kg

# Calculate properties
T_c = 25.0  # Temperature in Celsius
RH = 0.5    # Relative humidity (0-1)

w = humidity_ratio(T_c, RH)
h = enthalpy_kj_per_kg(T_c, w)

print(f"Humidity ratio: {w:.5f} kg/kg")
print(f"Enthalpy: {h:.2f} kJ/kg")
```

---

## Essential Commands

### CLI Commands

```bash
# View help
opengov-refrigeration --help

# List supported states
opengov-refrigeration list-states

# Envelope load calculation
opengov-refrigeration load-envelope \
  --Uwall 0.3 --Awall 500 \
  --Uroof 0.2 --Aroof 300 \
  --Tin -10 --Tout 35

# Compressor screening
opengov-refrigeration compressor \
  --Q 120 --Te -10 --Tc 35 \
  --ref NH3 --eta 0.45

# Machinery room ventilation
opengov-refrigeration vent-room \
  --L 30 --W 20 --H 12 --ach 30

# Generate BOD template
opengov-refrigeration report-template \
  --out my_project_bod.csv
```

### Development Commands

```bash
# Run tests
pytest -v

# Run tests with coverage
pytest --cov=open_gov_refrigeration --cov-report=term-missing

# Check code quality
ruff check .

# Format code
ruff format .

# Type checking
mypy src

# Run all checks
make all
```

---

## Common Use Cases

### Case 1: Cold Storage Room Design

```bash
# Step 1: Calculate envelope loads
opengov-refrigeration load-envelope \
  --Uwall 0.3 --Awall 800 \
  --Uroof 0.25 --Aroof 400 \
  --Tin -20 --Tout 35

# Step 2: Calculate infiltration
opengov-refrigeration load-infiltration \
  --ACH 0.5 --vol 20000 \
  --TinF -4 --ToutF 95

# Step 3: Calculate product load
opengov-refrigeration load-product \
  --mass 5000 --cp 3.5 --dT 30 --freeze 150000

# Step 4: Screen compressor
opengov-refrigeration compressor \
  --Q 200 --Te -25 --Tc 35 --ref NH3
```

### Case 2: Machinery Room Design

```bash
# Step 1: Calculate ventilation
opengov-refrigeration vent-room \
  --L 40 --W 25 --H 14 --ach 30

# Step 2: Screen relief device
opengov-refrigeration relief-screen \
  --A 15 --q 55 --hfg 1300

# Step 3: Check state requirements
opengov-refrigeration list-states
```

### Case 3: API Integration

```python
import httpx

# Client setup
client = httpx.Client(base_url="http://localhost:8000")

# Calculate envelope load
response = client.post("/load/envelope", json={
    "U_wall": 0.3,
    "A_wall": 500.0,
    "U_roof": 0.2,
    "A_roof": 300.0,
    "Tin": -10.0,
    "Tout": 35.0
})
print(response.json())

# Calculate compressor
response = client.post("/compressor", json={
    "Q_evap_kW": 100.0,
    "T_evap_C": -10.0,
    "T_cond_C": 35.0,
    "refrigerant": "NH3",
    "eta_carnot": 0.4
})
print(response.json())
```

---

## API Server Setup

### Start Development Server

```bash
# With auto-reload
uvicorn open_gov_refrigeration.api:app --reload

# Or use the script
./scripts/start_api.sh
```

### Access Documentation

Open your browser:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

### Production Deployment

```bash
# Install gunicorn
pip install gunicorn

# Run with multiple workers
gunicorn open_gov_refrigeration.api:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

---

## AI Agent Setup (Optional)

### Configure OpenAI API

```bash
# Set environment variable
export OPENAI_API_KEY="your-api-key-here"

# Or create .env file
cp .env.example .env
# Edit .env and add your key
```

### Use the Agent

```python
from open_gov_refrigeration.agent import RefrigerationAgent

# Initialize
agent = RefrigerationAgent()

# Perform calculations
result = agent.calculate_psychrometrics(T_c=25.0, RH=0.5)
print(result)

# Ask questions
response = agent.ask_agent(
    "What are the machinery room ventilation requirements per ASHRAE 15?"
)
print(response)

# Generate report
report = agent.generate_report({
    "project": "Cold Storage Expansion",
    "location": "California",
    "capacity": "150 tons",
    "refrigerant": "Ammonia"
})
print(report)
```

---

## Testing Your Installation

### Run Quick Test

```bash
# Single command test
opengov-refrigeration list-states
```

### Run Comprehensive Tests

```bash
# Full test suite
./scripts/run_all_tests.sh

# Or individual components
pytest -v                      # Tests
ruff check .                   # Linting
mypy src                       # Type checking
```

### Test API Endpoints

```bash
# Start server first
uvicorn open_gov_refrigeration.api:app &

# Run API tests
./scripts/test_api_endpoints.sh

# Stop server
pkill -f uvicorn
```

---

## Docker Quick Start

### Build and Run

```bash
# Build image
docker build -t opengov-refrigeration .

# Run container
docker run -d -p 8000:8000 opengov-refrigeration

# Or use docker-compose
docker-compose up -d
```

### Test Docker Deployment

```bash
# Check health
curl http://localhost:8000/health

# Test calculation
curl -X POST http://localhost:8000/psychro \
  -H "Content-Type: application/json" \
  -d '{"T_c": 25.0, "RH": 0.5}'

# View logs
docker-compose logs -f
```

### Stop Docker

```bash
docker-compose down
```

---

## Project Structure Overview

```
OpenGov-RefrigerationEngineering/
├── src/open_gov_refrigeration/    # Source code
│   ├── cli.py                     # CLI commands
│   ├── api.py                     # REST API
│   ├── agent.py                   # AI agent
│   ├── psychro.py                 # Psychrometrics
│   ├── envelope.py                # Loads
│   ├── compressor.py              # Compressor
│   └── ...                        # Other modules
├── tests/                         # Test suite
├── scripts/                       # Automation
├── README.md                      # Documentation
├── USAGE.md                       # Detailed guide
└── Makefile                       # Build automation
```

---

## Available Commands Summary

| Category | Command | Purpose |
|----------|---------|---------|
| **Info** | `list-states` | Show state profiles |
| **Psychro** | `psychro` | Humidity, enthalpy, dew point |
| **Loads** | `load-envelope` | Wall/roof heat loads |
| | `load-infiltration` | Air infiltration loads |
| | `load-product` | Product cooling loads |
| | `coil-load` | Coil performance |
| **Systems** | `compressor` | Compressor screening |
| | `line-drop` | Pressure drop |
| | `relief-screen` | Relief device sizing |
| | `vent-room` | Ventilation requirements |
| **Reports** | `report-template` | BOD template |

---

## Next Steps

1. **Read the Documentation**
   - [README.md](README.md) - Complete overview
   - [USAGE.md](USAGE.md) - Detailed usage guide
   - [VERIFICATION.md](VERIFICATION.md) - Verification details

2. **Try the Examples**
   - Run the CLI commands above
   - Start the API server
   - Test the Python API

3. **Explore the Code**
   - Review source in `src/open_gov_refrigeration/`
   - Check tests in `tests/`
   - Examine scripts in `scripts/`

4. **Deploy Your Application**
   - Use Docker for production
   - Set up API integration
   - Configure AI agent (optional)

---

## Getting Help

### Resources
- **README**: Comprehensive project documentation
- **USAGE.md**: Detailed command reference
- **API Docs**: http://localhost:8000/docs (when server running)
- **Source Code**: Well-documented Python modules

### Common Issues

**Issue**: Command not found  
**Solution**: Activate virtual environment: `source .venv/bin/activate`

**Issue**: Import errors  
**Solution**: Install dependencies: `pip install -r requirements.txt`

**Issue**: API won't start  
**Solution**: Check port 8000 is available: `lsof -i :8000`

**Issue**: Tests failing  
**Solution**: Reinstall: `make clean && make install`

---

## Support

**Author**: Nik Jois  
**Email**: nikjois@llamasearch.ai  
**Version**: 0.1.0  
**License**: MIT

---

**Welcome to OpenGov-RefrigerationEngineering!**

You're now ready to perform refrigeration engineering calculations for public-sector projects in California, Indiana, and Ohio.

Happy engineering!
