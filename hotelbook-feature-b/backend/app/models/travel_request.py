from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from app.db.database import Base
from datetime import datetime
import enum

class TravelStatus(str, enum.Enum):
    DRAFT = "draft"
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    COMPLETED = "completed"

class TravelType(str, enum.Enum):
    DOMESTIC = "domestic"
    INTERNATIONAL = "international"

class TravelRequest(Base):
    __tablename__ = "travel_requests"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Travel Details
    purpose = Column(Text, nullable=False)
    destination = Column(String, nullable=False)
    travel_type = Column(Enum(TravelType), nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    
    # Financial
    estimated_cost = Column(Float, nullable=False)
    funding_source = Column(String, nullable=False)
    project_code = Column(String, nullable=True)
    advance_required = Column(Float, default=0.0)
    
    # Status
    status = Column(Enum(TravelStatus), default=TravelStatus.DRAFT)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="travel_requests")
    approvals = relationship("Approval", back_populates="travel_request")
    bookings = relationship("Booking", back_populates="travel_request")
