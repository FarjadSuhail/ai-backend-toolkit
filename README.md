# AI Backend Toolkit

An incremental Python backend engineering project built with FastAPI. This checkpoint focuses on asynchronous endpoints, HTTP request handling, and data validation for AI-ready APIs.

## Features

- Asynchronous FastAPI endpoints
- Path and query parameters
- Pydantic request validation and field constraints
- Response models and output filtering
- Interactive Swagger documentation
- Simulated AI text generation (no real LLM connection)

## Setup

Requires Python 3.10 or later.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open Swagger UI at http://127.0.0.1:8000/docs or ReDoc at http://127.0.0.1:8000/redoc.

## API endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| GET | `/version` | Application version |
| GET | `/models` | List placeholder model names |
| GET | `/models/{model_id}` | Return the requested model identifier |
| GET | `/search?query=AI&limit=5` | Demonstrate query parameters |
| POST | `/generate` | Generate a simulated AI response |

## Example generation request

```json
{
  "prompt": "Explain machine learning",
  "model": "llama",
  "temperature": 0.7,
  "max_tokens": 500
}
```

The prompt is required; the other fields have defaults. The request model constrains prompt length, model choices, temperature and maximum tokens. Invalid inputs return HTTP 422. The response model filters undeclared output fields.

Generation is simulated; model names and generation settings do not represent connected providers.

## Next steps

- Refactor into routers, schemas and services
- Integrate external APIs using HTTPX
- Introduce FastAPI dependency injection
- Implement streaming responses and Server-Sent Events (SSE)
- Add automated tests, logging and error handling
