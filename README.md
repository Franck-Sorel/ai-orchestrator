# AI Orchestrator

Minimal FastAPI MVP for an AI orchestration backend.

## Features

- `POST /execute`
- Hardcoded routing:
  - prompts shorter than 100 characters use `cheap_model`
  - prompts 100 characters or longer use `strong_model`
- Mock provider response generation

## Run

Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Start the API:

```bash
uvicorn app.main:app --reload
```

Example request:

```bash
curl -X POST http://127.0.0.1:8000/execute \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Explain Kubernetes simply"}'
```

## Test

```bash
pytest
```
