from datetime import date, datetime

from sqlalchemy import Column, Date, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class Cat(Base):
    __tablename__ = "cats"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    name = Column(String(50), nullable=False)
    breed = Column(String(50), nullable=False)
    birth_date = Column(Date, nullable=True)
    gender = Column(String(10), nullable=True)
    weight = Column(Float, nullable=False)
    target_feeding_amount = Column(Integer, nullable=False)
    feeding_per_meal = Column(Integer, nullable=False)
    meals_per_day = Column(Integer, nullable=False)
    food_type = Column(String(100), nullable=True)
    color = Column(String(7), nullable=False)
    feeder_direction = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="cats")
    feeding_sessions = relationship("FeedingSession", back_populates="cat")
