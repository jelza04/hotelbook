from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.approval import ApprovalStatus

class ApprovalBase(BaseModel):
    comments: Optional[str] = None

class ApprovalCreate(ApprovalBase):
    travel_request_id: int
    approval_level: int

class ApprovalUpdate(BaseModel):
    status: ApprovalStatus
    comments: Optional[str] = None

class ApprovalResponse(ApprovalBase):
    id: int
    travel_request_id: int
    approver_id: int
    status: ApprovalStatus
    approval_level: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
