from fastapi import APIRouter
from ml.loader import get_model
import numpy as np
from utils.utils import load_config

router = APIRouter(prefix="/hotspots", tags=["Hotspots"])

# Loading the region wise hotspot data
config = load_config("hotspot_config.yaml")
HOTSPOT_DATA = config["hotspot_data"]

@router.get("/")
def get_hotspots():
    rf_model = get_model("xgb")
    scaler = get_model("xgb_scaler")

    hotspots = []
    active_outbreaks = 0
    level_map = {0: "Low", 1: "Medium", 2: "High"}

    for idx, region_info in enumerate(HOTSPOT_DATA):
        input_array = region_info["features"]
        input_scaled = scaler.transform([input_array])
        prediction = rf_model.predict(input_scaled)[0]
        proba = rf_model.predict_proba(input_scaled)[0]

        risk_level = level_map[int(prediction)]
        confidence = max(proba) * 100
        
        if risk_level == "High":
            active_outbreaks += 1

        growth_rate_pct = int(input_array[2] * 100)

        ai_insight = f"Model predicts {risk_level} risk with {confidence:.1f}% confidence. Primary driver: {growth_rate_pct}% case growth rate."

        # Generating mock trend array
        base = abs(growth_rate_pct) * 20
        trend = [max(10, min(5000, int(base * (1 + i*0.15)))) for i in range(7)]

        hotspots.append({
            "rank": idx + 1,
            "region": region_info["region"],
            "country": region_info["country"],
            "risk_level": risk_level,
            "risk_score": int(confidence*.9) if risk_level == "High" else int(confidence*.6),
            "confidence": round(confidence, 1),
            "growth_rate": growth_rate_pct,
            "r0": input_array[3],
            "trend": trend,
            "ai_insight": ai_insight
        })

    # Sort hotspots: High risk first, then confidence
    risk_weights = {"High": 3, "Medium": 2, "Low": 1}
    hotspots.sort(key=lambda x: (risk_weights[x["risk_level"]], x["confidence"]), reverse=True)
    for i, h in enumerate(hotspots):
        h["rank"] = i + 1

    return {
        "status": "success",
        "model_used": "RandomForestClassifier",
        "total": len(HOTSPOT_DATA),
        "active_outbreaks": active_outbreaks,
        "hotspots": hotspots
    }
