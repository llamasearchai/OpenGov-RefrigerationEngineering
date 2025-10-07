.PHONY: install test lint format typecheck clean build docker-build docker-run docker-stop help

install:
	python3 -m venv .venv
	.venv/bin/pip install --upgrade pip
	.venv/bin/pip install -e .
	.venv/bin/pip install -r requirements.txt

test:
	.venv/bin/pytest -v --cov=open_gov_refrigeration --cov-report=term-missing

test-quick:
	.venv/bin/pytest -q

lint:
	.venv/bin/ruff check .

format:
	.venv/bin/ruff format .

typecheck:
	.venv/bin/mypy src

clean:
	rm -rf .venv
	rm -rf build dist *.egg-info
	rm -rf .pytest_cache .ruff_cache .mypy_cache
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	rm -rf *.csv

build:
	.venv/bin/pip install --upgrade build
	.venv/bin/python -m build

docker-build:
	docker build -t opengov-refrigeration:latest .

docker-run:
	docker-compose up -d

docker-stop:
	docker-compose down

docker-logs:
	docker-compose logs -f

all: install test lint typecheck

help:
	@echo "OpenGov-RefrigerationEngineering Makefile"
	@echo ""
	@echo "Targets:"
	@echo "  install       - Create venv and install dependencies"
	@echo "  test          - Run tests with coverage"
	@echo "  test-quick    - Run tests quickly without coverage"
	@echo "  lint          - Run ruff linter"
	@echo "  format        - Format code with ruff"
	@echo "  typecheck     - Run mypy type checker"
	@echo "  clean         - Remove build artifacts and venv"
	@echo "  build         - Build distribution packages"
	@echo "  docker-build  - Build Docker image"
	@echo "  docker-run    - Run Docker container with docker-compose"
	@echo "  docker-stop   - Stop Docker container"
	@echo "  docker-logs   - Show Docker container logs"
	@echo "  all           - Run install, test, lint, and typecheck"
	@echo "  help          - Show this help message"
