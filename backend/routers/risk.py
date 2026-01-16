from fastapi import APIRouter
from pydantic import BaseModel
from utils.cds import asthma_recommendation

router = APIRouter(prefix="/risk", tags=["Risk"])

class RiskInput(BaseModel):
    aqi_us: int

@router.post("/predict")
def predict_risk(data: RiskInput):
    aqi = data.aqi_us

    if aqi <= 50:
        risk = "Low"
    elif aqi <= 100:
        risk = "Moderate"
    elif aqi <= 150:
        risk = "High"
    elif aqi <= 200:
        risk = "Very High"
    else:
        risk = "Hazardous"

    return {
        "risk_level": risk,
        "recommendation": asthma_recommendation(risk)
    }

