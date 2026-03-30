import os
import time
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Request
from openai import OpenAI
from pydantic import BaseModel

app = FastAPI()

# Metrics state
start_time = time.time()
request_count = 0
total_latency_ms = 0.0


@app.middleware("http")
async def track_metrics(request: Request, call_next):
    global request_count, total_latency_ms
    start = time.time()
    response = await call_next(request)
    elapsed_ms = (time.time() - start) * 1000
    request_count += 1
    total_latency_ms += elapsed_ms
    return response


class AskRequest(BaseModel):
    question: str


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "version": "1.0.0",
    }


@app.post("/ask")
def ask(body: AskRequest):
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="OPENAI_API_KEY environment variable is not set")
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": body.question}],
    )
    return {"answer": response.choices[0].message.content}


@app.get("/metrics")
def metrics():
    return {
        "total_requests": request_count,
        "average_latency_ms": round(total_latency_ms / request_count, 2) if request_count else 0,
        "uptime_seconds": round(time.time() - start_time, 2),
    }
