from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, Boolean
from sqlalchemy.orm import relationship
from app.db.database import Base
from datetime import datetime
import enum

class BookingType(str, enum.Enum):
    FLIGHT = "flight"
    TRAIN = "train"
    HOTEL = "hotel"
    CAR = "car"

class BookingStatus(str, enum.Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    travel_request_id = Column(Integer, ForeignKey("travel_requests.id"), nullable=False)
    
    booking_type = Column(Enum(BookingType), nullable=False)
    provider = Column(String, nullable=False)  # Airline, Hotel name, etc.
    booking_reference = Column(String, nullable=True)
    
    # Details
    from_location = Column(String, nullable=True)
    to_location = Column(String, nullable=True)
    departure_time = Column(DateTime, nullable=True)
    arrival_time = Column(DateTime, nullable=True)
    
    # Financial
    cost = Column(Float, nullable=False)
    status = Column(Enum(BookingStatus), default=BookingStatus.PENDING)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    travel_request = relationship("TravelRequest", back_populates="bookings")
