# Mault SA Demo

A FastAPI backend with an AI-powered Q&A endpoint and a Streamlit metrics dashboard.

## Endpoints

- **GET /health** — Returns service health status, UTC timestamp, and version.
- **POST /ask** — Accepts `{"question": "..."}` and returns an AI-generated answer via OpenAI's gpt-4o-mini.
- **GET /metrics** — Returns total request count, average latency in ms, and uptime in seconds.

Middleware tracks request count and latency across all endpoints.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your OpenAI API key
```

## Running

Start the API server:

```bash
export OPENAI_API_KEY=your-key-here
uvicorn app:app --reload
```

Start the dashboard (in a separate terminal):

```bash
streamlit run dashboard.py
```

The dashboard auto-refreshes every 5 seconds and displays live metrics plus a latency chart.
