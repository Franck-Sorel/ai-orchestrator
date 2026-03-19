# AI Orchestrator

Minimal FastAPI MVP for an AI orchestration backend.

## Features

- `POST /execute`
- Heuristic task analysis:
  - search-related prompts map to `search_required`
  - code-related prompts map to `code`
  - prompts longer than 200 characters map to `complex_reasoning`
  - everything else maps to `simple_qa`
- Provider selection via a scoring-based decision engine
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
