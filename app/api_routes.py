from fastapi import APIRouter
from .database import SessionLocal
from .models import SensorData

router = APIRouter()   # ← THIS LINE IS VERY IMPORTANT

@router.get("/data")
def get_data():
    db = SessionLocal()
    data = db.query(SensorData).all()
    db.close()

    return [
        {
            "sensor": d.sensor_value,
            "anomaly_score": d.anomaly_score,
            "attack_detected": d.attack_detected
        }
        for d in data
    ]