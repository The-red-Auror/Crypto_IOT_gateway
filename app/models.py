from sqlalchemy import Column, Integer, String, Float, Boolean
from .database import Base

class SensorData(Base):
    __tablename__ = "sensor_data"

    id = Column(Integer, primary_key=True, index=True)
    sensor_value = Column(String)
    anomaly_score = Column(Float)
    attack_detected = Column(Boolean)