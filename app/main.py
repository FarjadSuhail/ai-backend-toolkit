from fastapi import FastAPI
from pydantic import BaseModel

class GenerateRequest(BaseModel):
    prompt: str
    model: str = "llama"
    temperature: float = 0.7
    max_tokens: int = 100


class GenerateResponse(BaseModel):
    prompt: str
    model: str
    response: str

app = FastAPI(
    title ="AI Backend Toolkit",
    version="0.1.0",
)



@app.get("/")
async def root():
    return {"message": "Welcome to AI Backend Toolkit"}


# The decorator registers a Python function as a handler for a specific HTTP method and URL path.

# It tells FastAPI:
# - HTTP method: GET
# - URL path: /health
# - Handler: the function defined immediately below
# When an incoming request matches that method and path, FastAPI executes the registered function.


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/version")
async def get_version():
    return {"version": "0.1.0"}

# Q3. Why don't we need json.dumps()?
# Correct. More precisely, your function returns a Python dictionary, and FastAPI handles its serialization into JSON.

@app.get("/models")
async def get_models():
    return {"models": ["gpt", "llama", 'opus']}


# /GET/_id

@app.get("/models/{model_id}")
async def get_model(model_id: str):
    return {"model_id": model_id}

# Query params

@app.get("/search")
async def search(query: str, limit: int = 5):
    return {
        "query": query,
        "limit": limit
    }

# /POST

@app.post("/generate")
async def generate(request: GenerateRequest):
    return {
        "prompt": request.prompt,
        "model": request.model,
        "response": f"Simulated response to: {request.prompt}"
    }

@app.post("/generateRes", response_model=GenerateResponse)
async def generate(request: GenerateRequest):
    print(request)
    return {
        "prompt": request.prompt,
        "model": request.model,
        "response": f"Simulated response to: {request.prompt}",
    }