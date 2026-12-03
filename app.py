from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from model import predictor

app = FastAPI(title="Smart City Resource & Logistics Optimization API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Base directory for resolving static files safely
BASE_DIR = Path(__file__).resolve().parent

# Mock in-memory state representing city hubs
CITY_ZONES = [
    {"id": 0, "name": "Zone A - Central Hub", "lat": 13.170, "lng": 77.535, "fleet_capacity": 40},
    {"id": 1, "name": "Zone B - Logistics Park", "lat": 13.180, "lng": 77.545, "fleet_capacity": 30},
    {"id": 2, "name": "Zone C - Residential North", "lat": 13.160, "lng": 77.525, "fleet_capacity": 25},
    {"id": 3, "name": "Zone D - Commercial Sector", "lat": 13.190, "lng": 77.530, "fleet_capacity": 35},
    {"id": 4, "name": "Zone E - Industrial Corridor", "lat": 13.155, "lng": 77.550, "fleet_capacity": 50},
]

class PredictRequest(BaseModel):
    zone_id: int
    hour: int
    day_of_week: int
    traffic_index: float

@app.get("/api/zones")
def get_zones():
    return {"status": "success", "zones": CITY_ZONES}

@app.post("/api/predict-demand")
def predict_demand(req: PredictRequest):
    pred = predictor.predict(req.zone_id, req.hour, req.day_of_week, req.traffic_index)
    zone_data = next((z for z in CITY_ZONES if z["id"] == req.zone_id), None)
    
    alert = False
    if zone_data and pred > zone_data["fleet_capacity"]:
        alert = True

    return {
        "zone_id": req.zone_id,
        "predicted_demand_units": pred,
        "capacity_threshold_exceeded": alert,
        "status": "High Attention" if alert else "Normal"
    }

@app.get("/api/dashboard-summary")
def get_dashboard_summary():
    results = []
    for z in CITY_ZONES:
        pred = predictor.predict(zone_id=z["id"], hour=14, day_of_week=2, traffic_index=2.8)
        results.append({
            **z,
            "current_predicted_demand": pred,
            "status": "Alert: Overflow" if pred > z["fleet_capacity"] else "Balanced"
        })
    return {"summary": results}

# Root route registered BEFORE server starts
@app.get("/")
async def read_index():
    html_path = BASE_DIR / "index (3).html"
    if not html_path.exists():
        return HTMLResponse(
            content=f"<h3>Error: Could not find 'index (3).html' in {BASE_DIR}</h3>", 
            status_code=404
        )
    with open(html_path, "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=5000)