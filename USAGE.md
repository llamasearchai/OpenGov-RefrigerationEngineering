# OpenGov-RefrigerationEngineering Usage Guide

## Quick Start

### Installation

```bash
# Method 1: Using make
make install

# Method 2: Manual setup
python3 -m venv .venv
.venv/bin/pip install -e .
.venv/bin/pip install -r requirements.txt
```

### Running Tests

```bash
# Run all tests with comprehensive validation
./scripts/run_all_tests.sh

# Quick test
make test-quick

# Full test with coverage
make test
```

## Command-Line Interface (CLI)

### Basic Commands

#### List Supported States
```bash
opengov-refrigeration list-states
```

#### Psychrometric Calculations
```bash
# Calculate humidity ratio, enthalpy, and dew point
opengov-refrigeration psychro --T 25 --RH 0.5
```

#### Envelope Load Calculations
```bash
# Calculate wall and roof heat loads
opengov-refrigeration load-envelope \
  --Uwall 0.3 --Awall 500 \
  --Uroof 0.2 --Aroof 300 \
  --Tin -10 --Tout 35
```

#### Infiltration Load
```bash
# Calculate infiltration sensible load
opengov-refrigeration load-infiltration \
  --ACH 1.0 --vol 10000 \
  --TinF -4 --ToutF 90
```

#### Product/Process Load
```bash
# Calculate product cooling load
opengov-refrigeration load-product \
  --mass 1500 --cp 3.6 --dT 25 --freeze 0
```

#### Coil Load Calculations
```bash
# Calculate coil sensible/latent loads
opengov-refrigeration coil-load \
  --Tin 25 --RHin 0.5 \
  --Tout 10 --RHout 0.9 \
  --m 2.5
```

#### Line Pressure Drop
```bash
# Calculate refrigeration line pressure drop
opengov-refrigeration line-drop \
  --mdot 0.5 --rho 6 --mu 1e-5 \
  --D 0.05 --L 50 --f 0.02 --K 2
```

#### Compressor Screening
```bash
# Screen compressor requirements
opengov-refrigeration compressor \
  --Q 120 --Te -10 --Tc 35 \
  --ref NH3 --eta 0.45
```

#### Relief Device Screening
```bash
# Screen relief device requirements (indicative only)
opengov-refrigeration relief-screen \
  --A 12 --q 55 --hfg 1300
```

#### Machinery Room Ventilation
```bash
# Calculate machinery room ventilation requirements
opengov-refrigeration vent-room \
  --L 30 --W 20 --H 12 \
  --ach 30 --acfmaf 1
```

#### Generate Report Template
```bash
# Create Basis of Design template
opengov-refrigeration report-template \
  --out refrigeration_bod_template.csv
```

## FastAPI Server

### Starting the Server

```bash
# Method 1: Using script
./scripts/start_api.sh

# Method 2: Using uvicorn directly
.venv/bin/uvicorn open_gov_refrigeration.api:app --reload
```

### API Endpoints

The API server runs on `http://localhost:8000` with interactive documentation at `http://localhost:8000/docs`.

#### Health Check
```bash
curl http://localhost:8000/health
```

#### Get States
```bash
# List all states
curl http://localhost:8000/states

# Get specific state
curl http://localhost:8000/states/CA
```

#### Psychrometrics API
```bash
curl -X POST http://localhost:8000/psychro \
  -H "Content-Type: application/json" \
  -d '{"T_c": 25.0, "RH": 0.5}'
```

#### Envelope Load API
```bash
curl -X POST http://localhost:8000/load/envelope \
  -H "Content-Type: application/json" \
  -d '{
    "U_wall": 0.3, "A_wall": 200.0,
    "U_roof": 0.2, "A_roof": 100.0,
    "Tin": -10.0, "Tout": 35.0
  }'
```

#### Compressor API
```bash
curl -X POST http://localhost:8000/compressor \
  -H "Content-Type: application/json" \
  -d '{
    "Q_evap_kW": 100.0,
    "T_evap_C": -10.0,
    "T_cond_C": 35.0,
    "refrigerant": "NH3",
    "eta_carnot": 0.4
  }'
```

### Testing API Endpoints
```bash
# Run comprehensive API tests (requires server running)
./scripts/test_api_endpoints.sh
```

## Docker Deployment

### Building Docker Image
```bash
# Build image
docker build -t opengov-refrigeration:latest .

# Or use docker-compose
docker-compose build
```

### Running Container
```bash
# Start container
docker-compose up -d

# View logs
docker-compose logs -f

# Stop container
docker-compose down
```

### Complete Docker Build and Test
```bash
./scripts/build_and_test_docker.sh
```

## OpenAI Agent Integration

### Setup
```bash
# Set API key in environment
export OPENAI_API_KEY="your-api-key-here"

# Or create .env file (copy from .env.example)
cp .env.example .env
# Edit .env and add your API key
```

### Using the Agent

```python
from open_gov_refrigeration.agent import RefrigerationAgent

# Initialize agent
agent = RefrigerationAgent()

# Perform calculations
psychro = agent.calculate_psychrometrics(T_c=25.0, RH=0.5)
print(f"Humidity ratio: {psychro['w']:.5f} kg/kg")

# Ask questions
response = agent.ask_agent(
    "What are the key considerations for ammonia machinery room design?"
)
print(response)

# Generate reports
report = agent.generate_report({
    "project": "Cold Storage Facility",
    "location": "California",
    "capacity": "100 tons",
    "refrigerant": "NH3"
})
print(report)
```

## Development

### Code Quality

```bash
# Run linter
make lint

# Format code
make format

# Type checking
make typecheck

# All checks
make all
```

### Building Distribution

```bash
make build
# Creates dist/ with wheel and source distribution
```

## Safety and Compliance Notes

This toolkit provides **screening calculations only**. All designs must:

- Follow ASHRAE 15/34/90.1 standards
- Comply with IIAR 2/5/6/7 guidelines
- Meet IMC/IFC and NFPA requirements
- Satisfy OSHA PSM/RMP regulations
- Be approved by Authority Having Jurisdiction (AHJ)
- Use manufacturer data for equipment selection
- Be designed by qualified refrigeration engineers

Relief device sizing, hazard analysis, machinery room ventilation, detection, and controls must be performed per applicable standards and manufacturer recommendations.

## Troubleshooting

### Virtual Environment Issues
```bash
# Clean and reinstall
make clean
make install
```

### Test Failures
```bash
# Run with verbose output
.venv/bin/pytest -vv

# Run specific test
.venv/bin/pytest tests/test_api.py -v
```

### Docker Issues
```bash
# Clean docker resources
docker-compose down -v
docker system prune -f

# Rebuild from scratch
docker-compose build --no-cache
```

## Support

For issues, questions, or contributions, contact:
- Author: Nik Jois
- Email: nikjois@llamasearch.ai
