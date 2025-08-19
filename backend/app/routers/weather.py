from __future__ import annotations

import os
from typing import Optional

import httpx
from fastapi import APIRouter, HTTPException, Query


router = APIRouter(prefix="/weather", tags=["weather"])


@router.get("/")
async def get_weather(lat: float = Query(...), lon: float = Query(...)) -> dict:
    # Simple demo using open-meteo.com which does not require an API key
    url = (
        "https://api.open-meteo.com/v1/forecast?latitude="
        f"{lat}&longitude={lon}&hourly=temperature_2m,precipitation&current_weather=true"
    )
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(url)
        if resp.status_code != 200:
            raise HTTPException(status_code=resp.status_code, detail="Weather API error")
        return resp.json()

