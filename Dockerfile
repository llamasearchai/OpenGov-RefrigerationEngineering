FROM python:3.11-slim

LABEL maintainer="Nik Jois <nikjois@llamasearch.ai>"
LABEL description="OpenGov-RefrigerationEngineering: Screening toolkit for refrigeration/process cooling"

WORKDIR /app

RUN groupadd -r appuser && useradd -r -g appuser -u 1000 appuser

COPY pyproject.toml ./
COPY src/ ./src/
COPY tests/ ./tests/
COPY README.md ./

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -e . && \
    pip install --no-cache-dir pytest pytest-cov fastapi uvicorn httpx

RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

CMD ["python", "-m", "uvicorn", "open_gov_refrigeration.api:app", "--host", "0.0.0.0", "--port", "8000"]
