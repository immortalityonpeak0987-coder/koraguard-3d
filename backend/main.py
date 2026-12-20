import math, time, uuid, requests
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from strands import Agent, tool
from strands.models.gemini import GeminiModel

app = FastAPI(title="KoraGuard Global AWS Strands Backend")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

TTL_SECONDS = 1200  # 20 minutes auto-expiry
REPORTS = []

def haversine_km(lat1, lng1, lat2, lng2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))

def prune_expired():
    now = time.time()
    REPORTS[:] = [r for r in REPORTS if r["expiresAt"] > now]
    return REPORTS

@tool
def geocode_location(place_name: str) -> dict:
    """Resolve any city, highway, or landmark worldwide into latitude and longitude. Pass clean place names like 'London, UK' or 'Mathura, India'."""
    parts = [p.strip() for p in place_name.replace(" near ", ",").replace(" on ", ",").split(",") if p.strip()]
    queries = [place_name] + (parts[-1:] if parts else []) + ([" ".join(place_name.split()[-2:])] if len(place_name.split()) > 1 else [])
    for q in queries:
        try:
            res = requests.get(
                "https://nominatim.openstreetmap.org/search",
                params={"q": q, "format": "json", "limit": 1},
                headers={"User-Agent": "KoraGuard-WinterHacks/1.0"},
                timeout=6,
            ).json()
            if res:
                return {
                    "locationName": res[0].get("display_name", q).split(",")[0],
                    "lat": round(float(res[0]["lat"]), 5),
                    "lng": round(float(res[0]["lon"]), 5),
                }
        except Exception:
            pass
    return {"locationName": place_name, "lat": 27.85, "lng": 77.75}

@tool
def get_live_weather(lat: float, lng: float) -> dict:
    """Fetch live visibility, temperature, humidity, and dew-point fog risk for any coordinates worldwide."""
    try:
        url = (
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lng}"
            "&current=temperature_2m,relative_humidity_2m,visibility,dew_point_2m"
        )
        cur = requests.get(url, timeout=6).json().get("current", {})
        vis = cur.get("visibility", 800)
        temp = cur.get("temperature_2m", 8.0)
        dew = cur.get("dew_point_2m", 7.0)
        hum = cur.get("relative_humidity_2m", 88)
    except Exception:
        vis, temp, dew, hum = 200, 7.0, 6.4, 94
    risk = "SEVERE" if (vis < 250 or abs(temp - dew) < 1.5) else "MODERATE" if vis < 1000 else "CLEAR"
    return {"lat": lat, "lng": lng, "visibilityMeters": vis, "tempC": temp, "dewPointC": dew, "humidity": hum, "fogRisk": risk}

@tool
def log_fog_report(location_name: str, lat: float, lng: float, severity: str, note: str) -> dict:
    """Save a worldwide driver fog/black-ice report with 20-min TTL and 10km radius corroboration.
    severity must be one of: ZERO_VISIBILITY, DENSE_FOG, BLACK_ICE, CLEAR.
    """
    prune_expired()
    now = int(time.time())
    nearby = [r for r in REPORTS if haversine_km(r["lat"], r["lng"], float(lat), float(lng)) <= 10.0]
    item = {
        "reportId": str(uuid.uuid4())[:8],
        "locationName": location_name[:60],
        "lat": round(float(lat), 5),
        "lng": round(float(lng), 5),
        "severity": severity,
        "note": note[:140],
        "confidence": "CONFIRMED" if len(nearby) >= 1 else "UNVERIFIED",
        "corroborations": len(nearby) + 1,
        "createdAt": now,
        "expiresAt": now + TTL_SECONDS,
    }
    REPORTS.insert(0, item)
    return item

model = GeminiModel(model_id="gemini-2.5-flash")
fog_agent = Agent(
    model=model,
    tools=[geocode_location, get_live_weather, log_fog_report],
    system_prompt=(
        "You are KoraGuard, a global AWS Strands highway winter fog & black-ice safety copilot. "
        "When a driver reports a hazard anywhere in the world, ALWAYS: "
        "1) If lat/lng are not explicitly provided, call geocode_location on the mentioned city/highway/place. "
        "2) Call get_live_weather with those coordinates. "
        "3) Call log_fog_report with location_name, lat, lng, severity (ZERO_VISIBILITY, DENSE_FOG, BLACK_ICE, or CLEAR), and a short note. "
        "4) Reply in 1-2 short, calm driver-safety sentences with a recommended safe speed (km/h)."
    ),
)

class VoiceReport(BaseModel):
    transcript: str

@app.get("/status")
def status(lat: float = 27.85, lng: float = 77.75):
    active = prune_expired()
    weather = get_live_weather(lat, lng)
    nearby_severe = any(
        r["severity"] in ("ZERO_VISIBILITY", "BLACK_ICE") and haversine_km(r["lat"], r["lng"], lat, lng) <= 25.0
        for r in active
    )
    safe_speed = 30 if (nearby_severe or weather["fogRisk"] == "SEVERE") else 50 if weather["fogRisk"] == "MODERATE" else 80
    return {
        "engine": "AWS Strands Agents SDK (Global)",
        "weather": weather,
        "safeSpeedKmh": safe_speed,
        "activeCount": len(active),
        "reports": active,
    }

@app.post("/report")
def report(payload: VoiceReport):
    result = fog_agent(payload.transcript)
    alert_text = str(result).strip() or "Hazard logged by AWS Strands Agent. Reduce speed and use low-beam fog lights."
    latest = REPORTS[0] if REPORTS else None
    lat = latest["lat"] if latest else 27.85
    lng = latest["lng"] if latest else 77.75
    return {
        "agentAlert": alert_text,
        "latestReport": latest,
        "status": status(lat, lng),
    }