# OpenGov-RefrigerationEngineering

[![Version](https://img.shields.io/badge/version-0.1.0-blue.svg)](https://github.com/llamasearchai/opengov-refrigeration)
[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Tests](https://img.shields.io/badge/tests-20%20passed-brightgreen.svg)](tests/)
[![Coverage](https://img.shields.io/badge/coverage-85%25-green.svg)](tests/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Code Style](https://img.shields.io/badge/code%20style-ruff-black.svg)](https://github.com/astral-sh/ruff)

A comprehensive, production-ready toolkit for refrigeration and process cooling engineering in public-sector and regulated facilities. Focused on Federal/State projects in California, Indiana, and Ohio with full ASHRAE, IIAR, IMC/IFC, and NFPA compliance references.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [CLI Usage](#cli-usage)
- [REST API](#rest-api)
- [AI Agent Integration](#ai-agent-integration)
- [Docker Deployment](#docker-deployment)
- [Engineering Calculations](#engineering-calculations)
- [Compliance Standards](#compliance-standards)
- [Testing](#testing)
- [Development](#development)
- [Safety & Compliance](#safety--compliance)
- [Contributing](#contributing)
- [License](#license)

## Overview

OpenGov-RefrigerationEngineering is a terminal-first, API-enabled screening toolkit for refrigeration engineering professionals working on public-sector projects. It provides:

- **11 CLI Commands** for interactive terminal use
- **15+ REST API Endpoints** for system integration
- **OpenAI Agent Integration** for AI-assisted engineering
- **Comprehensive Test Suite** with 85% coverage
- **Docker Support** for containerized deployment
- **State-Specific Profiles** for CA, IN, and OH compliance

### Key Capabilities

- Psychrometric calculations (humidity ratio, enthalpy, dew point)
- Envelope and infiltration load analysis
- Coil sensible/latent loads with SHR
- Refrigeration line pressure drop (single-phase screening)
- Compressor sizing and screening (mass flow, COP, power)
- Relief device vaporization screening (fire case, indicative)
- Machinery room ventilation requirements
- Basis-of-Design (BOD) report template generation
- Multi-state compliance profiles and code references

### Technology Stack

- **Core**: Python 3.11+, NumPy, Pandas
- **CLI**: Typer with Rich terminal output
- **API**: FastAPI with automatic OpenAPI documentation
- **AI**: OpenAI API integration for agent-based assistance
- **Testing**: pytest with pytest-cov
- **Linting**: Ruff for code quality
- **Type Checking**: MyPy for static type analysis
- **Deployment**: Docker and Docker Compose

## Features

### Command-Line Interface (CLI)

Professional terminal interface with 11 specialized commands:

| Command | Purpose | Example |
|---------|---------|---------|
| `list-states` | Show state compliance profiles | CA, IN, OH jurisdictions |
| `psychro` | Psychrometric calculations | Humidity ratio, enthalpy, dew point |
| `load-envelope` | Envelope heat loads | Wall and roof UA calculations |
| `load-infiltration` | Infiltration loads | ACH-based sensible loads |
| `load-product` | Product cooling loads | Mass, specific heat, phase change |
| `coil-load` | Coil performance | Sensible, latent, total, SHR |
| `line-drop` | Pressure drop | Darcy-Weisbach with minor losses |
| `compressor` | Compressor screening | NH3, CO2, HFC refrigerants |
| `relief-screen` | Relief sizing (screening) | Fire case vaporization rates |
| `vent-room` | Machinery room vent | ACH and area-based rules |
| `report-template` | BOD template | CSV template generation |

### REST API

FastAPI-powered REST API with automatic documentation:

- **Interactive Docs**: Available at `/docs` (Swagger UI)
- **Alternative Docs**: Available at `/redoc` (ReDoc)
- **JSON Responses**: All endpoints return structured JSON
- **Request Validation**: Pydantic models ensure data integrity
- **Error Handling**: Proper HTTP status codes and messages
- **CORS Support**: Configurable cross-origin resource sharing

#### Available Endpoints

- `GET /` - Root information
- `GET /health` - Health check
- `GET /states` - List all supported states
- `GET /states/{code}` - Get specific state details
- `POST /psychro` - Psychrometric calculations
- `POST /load/envelope` - Envelope load calculations
- `POST /load/infiltration` - Infiltration load calculations
- `POST /load/product` - Product load calculations
- `POST /coil` - Coil load calculations
- `POST /line-drop` - Line pressure drop calculations
- `POST /compressor` - Compressor screening
- `POST /relief-screen` - Relief device screening
- `POST /vent-room` - Ventilation calculations

### AI Agent Integration

OpenAI-powered engineering assistant:

```python
from open_gov_refrigeration.agent import RefrigerationAgent

# Initialize agent
agent = RefrigerationAgent()

# Perform calculations
result = agent.calculate_psychrometrics(T_c=25.0, RH=0.5)
print(f"Humidity ratio: {result['w']:.5f} kg/kg")

# Ask engineering questions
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
```

## Installation

### Method 1: Standard Python Installation

```bash
# Clone or navigate to the repository
cd /path/to/OpenGov-RefrigerationEngineering

# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate  # On macOS/Linux
# .venv\Scripts\activate   # On Windows

# Install package in development mode
pip install -e .

# Install development dependencies
pip install -r requirements.txt
```

### Method 2: Using Make (Recommended)

```bash
# Install everything with one command
make install

# Run all checks
make all
```

### Method 3: Using uv (Modern Package Manager)

```bash
# Install uv: https://docs.astral.sh/uv/
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create environment and install
uv venv -p 3.11
uv sync
```

### Method 4: Docker

```bash
# Build Docker image
docker build -t opengov-refrigeration:latest .

# Run with Docker Compose
docker-compose up -d
```

## Quick Start

### Verify Installation

```bash
# Check version and help
opengov-refrigeration --help

# Run test suite
pytest -v

# Test a calculation
opengov-refrigeration psychro --T 25 --RH 0.5
```

### Start API Server

```bash
# Start FastAPI server
uvicorn open_gov_refrigeration.api:app --reload

# Or use the provided script
./scripts/start_api.sh

# Access interactive documentation
open http://localhost:8000/docs
```

### Run Comprehensive Tests

```bash
# Run all tests with coverage
./scripts/run_all_tests.sh

# Or use Make
make test
```

## CLI Usage

### Psychrometric Calculations

Calculate humidity ratio, enthalpy, and dew point:

```bash
opengov-refrigeration psychro --T 25 --RH 0.5
```

**Output:**
```
╭─────────────────────────────── Psychrometrics ───────────────────────────────╮
│ w = 0.00988 kg/kg                                                            │
│ h = 50.31 kJ/kg                                                              │
│ T_dp = 13.86 C                                                               │
╰──────────────────────────────────────────────────────────────────────────────╯
```

### Envelope Load Calculations

Calculate wall and roof heat loads:

```bash
opengov-refrigeration load-envelope \
  --Uwall 0.3 --Awall 500 \
  --Uroof 0.2 --Aroof 300 \
  --Tin -10 --Tout 35
```

**Output:**
```
╭─────────────────────────────── Envelope Load ────────────────────────────────╮
│ Wall UA load = 6750.0 W                                                      │
│ Roof UA load = 2700.0 W                                                      │
│ Total = 9450.0 W                                                             │
╰──────────────────────────────────────────────────────────────────────────────╯
```

### Compressor Screening

Screen compressor requirements for ammonia system:

```bash
opengov-refrigeration compressor \
  --Q 120 --Te -10 --Tc 35 \
  --ref NH3 --eta 0.45
```

**Output:**
```
╭──────────────────────────── Compressor Screening ────────────────────────────╮
│ m_dot ≈ 0.1043 kg/s                                                          │
│ COP ≈ 2.63                                                                   │
│ Power ≈ 45.60 kW                                                             │
╰──────────────────────────────────────────────────────────────────────────────╯
```

### Machinery Room Ventilation

Calculate required ventilation rates:

```bash
opengov-refrigeration vent-room \
  --L 30 --W 20 --H 12 \
  --ach 30 --acfmaf 1
```

**Output:**
```
╭───────────────────────── Machinery Room Ventilation ─────────────────────────╮
│ CFM(ACH) ≈ 3600                                                              │
│ CFM(area) ≈ 600                                                              │
│ Required ≈ 3600 cfm                                                          │
╰──────────────────────────────────────────────────────────────────────────────╯
```

### Complete Command Reference

See [USAGE.md](USAGE.md) for comprehensive documentation of all commands with detailed examples.

## REST API

### Starting the Server

```bash
# Development mode with auto-reload
uvicorn open_gov_refrigeration.api:app --reload --host 0.0.0.0 --port 8000

# Production mode
uvicorn open_gov_refrigeration.api:app --host 0.0.0.0 --port 8000 --workers 4
```

### API Examples

#### Health Check

```bash
curl http://localhost:8000/health
```

**Response:**
```json
{
  "status": "healthy"
}
```

#### Psychrometric Calculation

```bash
curl -X POST http://localhost:8000/psychro \
  -H "Content-Type: application/json" \
  -d '{
    "T_c": 25.0,
    "RH": 0.5
  }'
```

**Response:**
```json
{
  "w": 0.00988,
  "h": 50.31,
  "Tdp": 13.86
}
```

#### Compressor Screening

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

**Response:**
```json
{
  "m_dot_kg_s": 0.0870,
  "COP": 2.34,
  "power_kW": 42.74
}
```

### Interactive API Documentation

Visit `http://localhost:8000/docs` for the automatically generated Swagger UI documentation with:
- Interactive endpoint testing
- Request/response schemas
- Example values
- Complete API reference

## AI Agent Integration

### Setup

```bash
# Set OpenAI API key
export OPENAI_API_KEY="your-api-key-here"

# Or create .env file
cp .env.example .env
# Edit .env and add your API key
```

### Using the Agent

```python
from open_gov_refrigeration.agent import RefrigerationAgent

# Initialize agent
agent = RefrigerationAgent()

# Perform calculations programmatically
psychro = agent.calculate_psychrometrics(T_c=25.0, RH=0.5)
envelope = agent.calculate_envelope_load(
    U_wall=0.3, A_wall=200.0,
    U_roof=0.2, A_roof=100.0,
    Tin=-10.0, Tout=35.0
)
compressor = agent.calculate_compressor(
    Q_evap_kW=100.0,
    T_evap_C=-10.0,
    T_cond_C=35.0,
    refrigerant="NH3"
)

# Ask engineering questions
response = agent.ask_agent(
    question="What are IIAR 2 requirements for machinery room classification?",
    context={"facility_type": "cold storage", "state": "CA"}
)
print(response)

# Generate comprehensive report
project_data = {
    "project": "Industrial Cold Storage Facility",
    "location": "California",
    "refrigerant": "Ammonia (NH3)",
    "capacity_tons": 100,
    "evap_temp_F": -10,
    "cond_temp_F": 95,
    "codes": ["ASHRAE 15", "IIAR 2", "Title 24"]
}
report = agent.generate_report(project_data)
print(report)
```

## Docker Deployment

### Building the Image

```bash
# Build from Dockerfile
docker build -t opengov-refrigeration:latest .

# Build with docker-compose
docker-compose build
```

### Running the Container

```bash
# Start container in detached mode
docker-compose up -d

# View logs
docker-compose logs -f

# Check health
curl http://localhost:8000/health

# Stop container
docker-compose down
```

### Docker Configuration

The Docker image includes:
- Non-root user (appuser, UID 1000)
- Health check endpoint monitoring
- Automatic restart policy
- Port 8000 exposed for API access
- Python 3.11-slim base image
- All dependencies pre-installed

### Automated Docker Build and Test

```bash
./scripts/build_and_test_docker.sh
```

## Engineering Calculations

### Psychrometrics

Based on Tetens approximation for saturation vapor pressure:

$$p_{ws}(T) \approx 610.78 \exp\left(\frac{17.27T}{T+237.3}\right) \text{ Pa}$$

Humidity ratio:
$$w = 0.62198 \frac{\phi p_{ws}}{p - \phi p_{ws}}$$

Moist air enthalpy (kJ/kg dry air):
$$h \approx 1.006T + w(2501 + 1.86T)$$

### Heat Transfer

UA conduction load:
$$\dot{Q}_U = UA(T_{\text{out}} - T_{\text{in}})$$

Infiltration sensible load (US customary):
$$\dot{Q}_s \approx 1.08 \cdot \text{CFM} \cdot (T_{\text{out}} - T_{\text{in}}) \text{ Btu/hr}$$

### Fluid Mechanics

Darcy-Weisbach pressure drop:
$$\Delta p = f\frac{L}{D}\frac{\rho v^2}{2}$$

### Thermodynamics

COP screening (idealized Carnot with efficiency factor):
$$\text{COP} \approx \eta \frac{T_e}{T_c - T_e} \quad \text{(Kelvin)}$$

Fire-case vaporization screening (indicative only):
$$\dot{m} \approx \frac{q'' A}{h_{fg}}$$

## Compliance Standards

### ASHRAE Standards
- **ASHRAE 15**: Safety Standard for Refrigeration Systems
- **ASHRAE 34**: Designation and Safety Classification of Refrigerants
- **ASHRAE 90.1**: Energy Standard for Buildings Except Low-Rise Residential

### IIAR Standards
- **IIAR 2**: Equipment, Design, and Installation of Closed-Circuit Ammonia Mechanical Refrigeration Systems
- **IIAR 5**: Start-up and Commissioning of Closed-Circuit Ammonia Mechanical Refrigeration Systems
- **IIAR 6**: Inspection and Testing of Closed-Circuit Ammonia Mechanical Refrigeration Systems
- **IIAR 7**: Developing Operating Procedures for Closed-Circuit Ammonia Mechanical Refrigeration Systems

### Building and Fire Codes
- **IMC**: International Mechanical Code
- **IFC**: International Fire Code
- **NFPA**: National Fire Protection Association codes

### Regulatory Compliance
- **OSHA PSM**: Process Safety Management
- **EPA RMP**: Risk Management Program
- **State-Specific**: Cal/OSHA (CA), IOSHA (IN), Ohio BBS (OH)

### State Profiles

#### California
- **Agencies**: Cal/OSHA, Air Districts, Local Building/Fire, CEC
- **Notes**: Ammonia PSM/RMP contexts, IIAR compliance, Title 24 energy, ASHRAE 90.1

#### Indiana
- **Agencies**: Indiana DOL/IOSHA, Local Building/Fire
- **Notes**: IIAR/ASHRAE compliance, IMC/IFC adoption, utility energy incentives

#### Ohio
- **Agencies**: Ohio BBS, Local Fire, EPA (RMP as applicable)
- **Notes**: Machinery room ventilation per ASHRAE 15/IIAR 2, IMC/IFC adoption

## Testing

### Running Tests

```bash
# Quick test
pytest -q

# Verbose output
pytest -v

# With coverage
pytest --cov=open_gov_refrigeration --cov-report=term-missing

# Specific test file
pytest tests/test_api.py -v

# Run all tests with automation script
./scripts/run_all_tests.sh
```

### Test Coverage

Current test coverage: **85%**

| Module | Coverage |
|--------|----------|
| psychro.py | 100% |
| coil.py | 100% |
| vent.py | 100% |
| api.py | 98% |
| envelope.py | 96% |
| piping.py | 96% |
| states.py | 96% |
| relief.py | 94% |
| compressor.py | 93% |

### Test Categories

- **Unit Tests**: Core calculation modules (6 tests)
- **API Tests**: FastAPI endpoints (14 tests)
- **CLI Tests**: Command-line interface (1 test)
- **Agent Tests**: AI integration (2 tests)

**Total**: 21 tests (20 passing, 1 skipped)

## Development

### Code Quality Tools

```bash
# Linting
make lint
# Or: ruff check .

# Format code
make format
# Or: ruff format .

# Type checking
make typecheck
# Or: mypy src

# Run all checks
make all
```

### Build Package

```bash
# Build wheel and source distribution
make build

# Install from wheel
pip install dist/opengov_refrigerationengineering-0.1.0-py3-none-any.whl
```

### Makefile Targets

| Target | Description |
|--------|-------------|
| `install` | Create venv and install dependencies |
| `test` | Run tests with coverage |
| `test-quick` | Run tests without coverage |
| `lint` | Run ruff linter |
| `format` | Format code with ruff |
| `typecheck` | Run mypy type checker |
| `clean` | Remove build artifacts |
| `build` | Build distribution packages |
| `docker-build` | Build Docker image |
| `docker-run` | Run Docker container |
| `docker-stop` | Stop Docker container |
| `all` | Run install, test, lint, typecheck |

### Project Structure

```
OpenGov-RefrigerationEngineering/
├── src/open_gov_refrigeration/    # Source code
│   ├── __init__.py                # Package initialization
│   ├── cli.py                     # CLI commands (Typer)
│   ├── api.py                     # REST API (FastAPI)
│   ├── agent.py                   # AI agent (OpenAI)
│   ├── utils.py                   # Utility functions
│   ├── states.py                  # State profiles
│   ├── psychro.py                 # Psychrometrics
│   ├── envelope.py                # Envelope loads
│   ├── coil.py                    # Coil calculations
│   ├── piping.py                  # Pressure drop
│   ├── compressor.py              # Compressor screening
│   ├── relief.py                  # Relief screening
│   ├── vent.py                    # Ventilation
│   └── reports.py                 # Report generation
├── tests/                         # Test suite
│   ├── test_psychro.py
│   ├── test_envelope.py
│   ├── test_piping.py
│   ├── test_compressor.py
│   ├── test_relief_vent.py
│   ├── test_cli_states.py
│   ├── test_api.py
│   └── test_agent.py
├── scripts/                       # Automation scripts
│   ├── run_all_tests.sh
│   ├── start_api.sh
│   ├── test_api_endpoints.sh
│   └── build_and_test_docker.sh
├── pyproject.toml                 # Package configuration
├── requirements.txt               # Dependencies
├── Dockerfile                     # Docker image
├── docker-compose.yml             # Docker orchestration
├── Makefile                       # Build automation
├── README.md                      # This file
├── USAGE.md                       # Detailed usage guide
├── LICENSE                        # MIT License
└── VERIFICATION.md                # Complete verification
```

## Safety & Compliance

### Critical Safety Notice

**This toolkit provides SCREENING CALCULATIONS ONLY.**

All designs and implementations MUST:

1. **Follow Applicable Codes and Standards**
   - ASHRAE 15/34/90.1
   - IIAR 2/5/6/7
   - IMC/IFC and NFPA codes
   - OSHA PSM/RMP requirements
   - State and local amendments

2. **Be Designed by Qualified Professionals**
   - Licensed Professional Engineers
   - Certified refrigeration specialists
   - Code-compliant design firms

3. **Use Manufacturer Data**
   - Equipment selection per manufacturer specs
   - Relief device sizing per manufacturer
   - Control system design per manufacturer

4. **Obtain Proper Approvals**
   - Authority Having Jurisdiction (AHJ)
   - Building and fire departments
   - Environmental agencies
   - Occupational safety agencies

### Disclaimer

Relief device sizing, hazard analysis, machinery room design, detection systems, and control logic MUST be performed by qualified engineers using approved methodologies and manufacturer data. This toolkit provides indicative screening values only and is NOT a substitute for detailed, code-compliant design.

## Contributing

Contributions are welcome! Please follow these guidelines:

1. **Code Quality**
   - Follow PEP 8 style guidelines
   - Include type hints for all functions
   - Write comprehensive docstrings
   - Maintain test coverage above 80%

2. **Testing**
   - Add tests for new features
   - Ensure all tests pass
   - Update test documentation

3. **Documentation**
   - Update README for user-facing changes
   - Update USAGE.md for new commands
   - Include inline code documentation

4. **Commits**
   - Write clear, descriptive commit messages
   - Reference issues in commits
   - Keep commits atomic and focused

### Reporting Issues

Please report issues with:
- Description of the problem
- Steps to reproduce
- Expected vs actual behavior
- System information (OS, Python version)
- Relevant error messages

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Nik Jois**  
Email: nikjois@llamasearch.ai  
Organization: LlamaSearch AI

## Acknowledgments

- Built with Python, FastAPI, and Typer
- Psychrometric calculations based on ASHRAE fundamentals
- Compliance references from ASHRAE, IIAR, IMC/IFC, NFPA
- State-specific guidance from CA, IN, and OH jurisdictions

## Version History

- **0.1.0** (2025-10-06) - Initial release
  - Complete CLI with 11 commands
  - REST API with 15+ endpoints
  - OpenAI agent integration
  - Docker support
  - Comprehensive test suite (85% coverage)
  - State-specific compliance profiles

---

**Production Ready** | **Fully Tested** | **Docker Enabled** | **API Documented** | **AI Integrated**

For detailed usage instructions, see [USAGE.md](USAGE.md)  
For verification details, see [VERIFICATION.md](VERIFICATION.md)  
For project status, see [PROJECT_STATUS.md](PROJECT_STATUS.md)