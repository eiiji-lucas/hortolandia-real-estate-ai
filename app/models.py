from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    neighborhood = Column(String, index=True)
    city = Column(String, index=True)
    state = Column(String)
    property_type = Column(String, index=True)
    price = Column(Float, index=True)
    area_m2 = Column(Float)
    bedrooms = Column(Integer)
    bathrooms = Column(Integer)
    parking_spaces = Column(Integer)
    latitude = Column(Float)
    longitude = Column(Float)
    source = Column(String)
    listing_url = Column(String, unique=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    history = relationship("PriceHistory", back_populates="property", cascade="all, delete-orphan")


class PriceHistory(Base):
    __tablename__ = "price_history"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"))
    price = Column(Float)
    collected_at = Column(DateTime, default=datetime.utcnow)

    property = relationship("Property", back_populates="history")


class PredictionLog(Base):
    __tablename__ = "prediction_logs"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, nullable=True)
    predicted_price = Column(Float)
    model_name = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


class OpportunityAlert(Base):
    __tablename__ = "opportunity_alerts"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer)
    expected_price = Column(Float)
    discount_pct = Column(Float)
    sent = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)