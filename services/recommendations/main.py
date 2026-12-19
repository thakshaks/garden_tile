import json
import math
from typing import Literal
from urllib.parse import urlencode
from urllib.request import urlopen

from fastapi import FastAPI
from pydantic import BaseModel, Field

from engine import suggest

app = FastAPI(title="recommendations")


@app.get("/health/")
def health():
    return {"service": "recommendations", "ready": True}


class Preferences(BaseModel):
    space: Literal["Indoor", "Outdoor", "Balcony"]
    light: Literal["indirect", "sun", "partial"]
    climate: Literal["auto", "cool", "mild", "warm"]
    trends: list[str] = Field(default_factory=list, max_length=12)
    latitude: float | None = Field(None, ge=-90, le=90)
    longitude: float | None = Field(None, ge=-180, le=180)


def weather(lat, lon):
    query = urlencode(dict(latitude=round(lat, 2), longitude=round(lon, 2),
                           daily="temperature_2m_min,temperature_2m_max",
                           forecast_days=7, timezone="auto"))
    with urlopen("https://api.open-meteo.com/v1/forecast?" + query, timeout=4) as response:
        daily = json.load(response)["daily"]
    lows, highs = daily["temperature_2m_min"], daily["temperature_2m_max"]
    if len(lows) != 7 or len(highs) != 7 or not all(map(math.isfinite, lows + highs)):
        raise ValueError
    return min(lows), max(highs)


@app.post("/suggest/")
def recommend(p: Preferences):
    forecast = None
    warnings = []
    if (p.latitude is not None and p.longitude is not None
            and p.space != "Indoor" and p.climate == "auto"):
        try:
            forecast = weather(p.latitude, p.longitude)
        except (OSError, ValueError, TypeError, KeyError):
            warnings.append("Forecast unavailable. Using a broad latitude estimate.")
    result = suggest(p.space, p.light, p.climate, p.latitude, p.trends, forecast)
    result["warnings"] = warnings
    return result
