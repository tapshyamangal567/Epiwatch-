from fastapi import APIRouter
from utils.utils import load_config
router = APIRouter(prefix="/risk_map", tags=["Risk Map"])

# Load region wise risk data
config = load_config("risk_map_config.yaml")
REGIONS_DATA = config.get("regions", [])

@router.get("/")
def get_risk_map():
    high = len([r for r in REGIONS_DATA if r["risk_level"]=="High"])
    medium = len([r for r in REGIONS_DATA if r["risk_level"]=="Medium"])
    low = len([r for r in REGIONS_DATA if r["risk_level"]=="Low"])
    avg_r0 = round(sum(r["r0"] for r in REGIONS_DATA)/len(REGIONS_DATA),2)
    return {
        "status": "success",
        "total_regions": len(REGIONS_DATA),
        "summary": {
            "high_risk": high,
            "medium_risk": medium,
            "low_risk": low,
            "avg_r0": avg_r0,
            "active_outbreaks": len([r for r in REGIONS_DATA 
                                     if r["risk_score"] > 75])
        },
        "regions": REGIONS_DATA
    }

@router.get("/geojson")
def get_geojson():
    features = []
    for r in REGIONS_DATA:
        features.append({
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [r["lng"], r["lat"]]
            },
            "properties": r
        })
    return {"type": "FeatureCollection", "features": features}
