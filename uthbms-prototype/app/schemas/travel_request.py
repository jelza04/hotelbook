from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.models.travel_request import TravelStatus, TravelType

class TravelRequestBase(BaseModel):
    purpose: str
    destination: str
    travel_type: TravelType
    start_date: datetime
    end_date: datetime
    estimated_cost: float
    funding_source: str
    project_code: Optional[str] = None
    advance_required: Optional[float] = 0.0

class TravelRequestCreate(TravelRequestBase):
    pass

class TravelRequestUpdate(BaseModel):
    purpose: Optional[str] = None
    destination: Optional[str] = None
    travel_type: Optional[TravelType] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    estimated_cost: Optional[float] = None
    funding_source: Optional[str] = None
    project_code: Optional[str] = None
    advance_required: Optional[float] = None

class TravelRequestResponse(TravelRequestBase):
    id: int
    user_id: int
    status: TravelStatus
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
