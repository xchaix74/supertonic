# app_main.py
# Thin wrapper only. Owner logic untouched.
# Purpose: start owner FastAPI server with local assets, add /health.
# Owner server already exposes native /v1/* + OpenAI alias POST /v1/audio/speech.
# This file only sets cache dir, builds owner app, adds /health.

import os
import uvicorn
from supertonic.server.app import create_app

# Local assets only. No download if assets exist.
os.environ.setdefault("SUPERTONIC_CACHE_DIR", "/app/assets")
os.environ.setdefault("SUPERTONIC_LOG_LEVEL", "INFO")

app = create_app(model="supertonic-3")

@app.get("/health")
async def health():
    state = getattr(app.state, "server_state", None)
    ready = bool(state and getattr(state, "is_ready", False))
    return {"status": "ok" if ready else "starting", "ready": ready, "model": "supertonic-3"}

if __name__ == "__main__":
    port = int(os.getenv("SERVICE_PORT", "8000"))
    uvicorn.run(app, host="0.0.0.0", port=port)
