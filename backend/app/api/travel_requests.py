from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.database import get_db
from app.models.user import User
from app.models.travel_request import TravelRequest, TravelStatus
from app.schemas.travel_request import TravelRequestCreate, TravelRequestResponse, TravelRequestUpdate
from app.core.security import get_current_active_user

router = APIRouter(prefix="/travel-requests", tags=["Travel Requests"])

@router.post("/", response_model=TravelRequestResponse, status_code=status.HTTP_201_CREATED)
def create_travel_request(
    request: TravelRequestCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    db_request = TravelRequest(
        user_id=current_user.id,
        **request.model_dump()
    )
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

@router.get("/", response_model=List[TravelRequestResponse])
def get_travel_requests(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    # Users can only see their own requests, unless they're approvers
    if current_user.role in ["hod", "dean", "finance", "admin"]:
        requests = db.query(TravelRequest).offset(skip).limit(limit).all()
    else:
        requests = db.query(TravelRequest).filter(
            TravelRequest.user_id == current_user.id
        ).offset(skip).limit(limit).all()
    return requests

@router.get("/{request_id}", response_model=TravelRequestResponse)
def get_travel_request(
    request_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    request = db.query(TravelRequest).filter(TravelRequest.id == request_id).first()
    if not request:
        raise HTTPException(status_code=404, detail="Travel request not found")
    
    # Check permission
    if request.user_id != current_user.id and current_user.role not in ["hod", "dean", "finance", "admin"]:
        raise HTTPException(status_code=403, detail="Not authorized to view this request")
    
    return request

@router.put("/{request_id}", response_model=TravelRequestResponse)
def update_travel_request(
    request_id: int,
    request_update: TravelRequestUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    request = db.query(TravelRequest).filter(TravelRequest.id == request_id).first()
    if not request:
        raise HTTPException(status_code=404, detail="Travel request not found")
    
    # Only owner can update their own request, and only if it's in draft
    if request.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this request")
    
    if request.status != TravelStatus.DRAFT:
        raise HTTPException(status_code=400, detail="Cannot update submitted request")
    
    # Update fields
    for key, value in request_update.model_dump(exclude_unset=True).items():
        setattr(request, key, value)
    
    db.commit()
    db.refresh(request)
    return request

@router.post("/{request_id}/submit", response_model=TravelRequestResponse)
def submit_travel_request(
    request_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    request = db.query(TravelRequest).filter(TravelRequest.id == request_id).first()
    if not request:
        raise HTTPException(status_code=404, detail="Travel request not found")
    
    if request.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    if request.status != TravelStatus.DRAFT:
        raise HTTPException(status_code=400, detail="Request already submitted")
    
    request.status = TravelStatus.PENDING
    db.commit()
    db.refresh(request)
    return request

@router.delete("/{request_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_travel_request(
    request_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    request = db.query(TravelRequest).filter(TravelRequest.id == request_id).first()
    if not request:
        raise HTTPException(status_code=404, detail="Travel request not found")
    
    if request.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    if request.status != TravelStatus.DRAFT:
        raise HTTPException(status_code=400, detail="Cannot delete submitted request")
    
    db.delete(request)
    db.commit()
    return None
