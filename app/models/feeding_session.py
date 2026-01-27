from datetime import datetime

from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class FeedingSession(Base):
    __tablename__ = "feeding_sessions"

    id = Column(Integer, primary_key=True, index=True)
    cat_id = Column(Integer, ForeignKey("cats.id"), nullable=False, index=True)
    device_id = Column(Integer, ForeignKey("devices.id"), nullable=False, index=True)
    amount_g = Column(Integer, nullable=False)
    duration_seconds = Column(Integer, nullable=True)
    body_temperature = Column(Float, nullable=True)
    weight_before = Column(Float, nullable=True)
    weight_after = Column(Float, nullable=True)
    feeding_type = Column(String(20), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    cat = relationship("Cat", back_populates="feeding_sessions")
    device = relationship("Device", back_populates="feeding_sessions")
