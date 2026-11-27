"""Carbon Bouncer — FastAPI Web App for Fly.io Hacksgiving 2026."""

import os
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse

from bouncer import evaluate_prompt, get_ledger_stats, init_db

app = FastAPI(title="Carbon Bouncer — Fly.io Hacksgiving 2026")
init_db()


@app.get("/")
async def home():
    return FileResponse(os.path.join(os.path.dirname(__file__), "index.html"), media_type="text/html")


@app.get("/api/stats")
async def stats():
    return get_ledger_stats()


@app.post("/api/bounce")
async def bounce(request: Request):
    body = await request.json()
    prompt = str(body.get("prompt", "")).strip()
    if not prompt:
        raise HTTPException(status_code=400, detail="Prompt is required.")
    return await evaluate_prompt(prompt[:2000])
