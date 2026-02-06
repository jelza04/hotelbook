from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.database import get_db
from app.models.user import User, UserRole
from app.models.approval import Approval, ApprovalStatus
from app.models.travel_request import TravelRequest, TravelStatus
from app.schemas.approval import ApprovalResponse, ApprovalUpdate
from app.core.security import get_current_active_user

router = APIRouter(prefix="/approvals", tags=["Approvals"])

@router.get("/pending", response_model=List[ApprovalResponse])
def get_pending_approvals(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get all pending approvals for the current user"""
    if current_user.role not in [UserRole.HOD, UserRole.DEAN, UserRole.FINANCE, UserRole.ADMIN]:
        raise HTTPException(status_code=403, detail="Not authorized to approve requests")
    
    approvals = db.query(Approval).filter(
        Approval.approver_id == current_user.id,
        Approval.status == ApprovalStatus.PENDING
    ).all()
    return approvals

@router.put("/{approval_id}", response_model=ApprovalResponse)
def update_approval(
    approval_id: int,
    approval_update: ApprovalUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Approve or reject a travel request"""
    approval = db.query(Approval).filter(Approval.id == approval_id).first()
    if not approval:
        raise HTTPException(status_code=404, detail="Approval not found")
    
    if approval.approver_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this approval")
    
    if approval.status != ApprovalStatus.PENDING:
        raise HTTPException(status_code=400, detail="Approval already processed")
    
    # Update approval
    approval.status = approval_update.status
    approval.comments = approval_update.comments
    
    # Update travel request status if approved/rejected
    travel_request = db.query(TravelRequest).filter(
        TravelRequest.id == approval.travel_request_id
    ).first()
    
    if approval_update.status == ApprovalStatus.APPROVED:
        # Check if this is the final approval level
        all_approvals = db.query(Approval).filter(
            Approval.travel_request_id == approval.travel_request_id
        ).all()
        
        if all(a.status == ApprovalStatus.APPROVED for a in all_approvals):
            travel_request.status = TravelStatus.APPROVED
    elif approval_update.status == ApprovalStatus.REJECTED:
        travel_request.status = TravelStatus.REJECTED
    
    db.commit()
    db.refresh(approval)
    return approval

@router.get("/request/{request_id}", response_model=List[ApprovalResponse])
def get_approvals_for_request(
    request_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get all approvals for a specific travel request"""
    travel_request = db.query(TravelRequest).filter(TravelRequest.id == request_id).first()
    if not travel_request:
        raise HTTPException(status_code=404, detail="Travel request not found")
    
    # Check permission
    if travel_request.user_id != current_user.id and current_user.role not in [UserRole.HOD, UserRole.DEAN, UserRole.FINANCE, UserRole.ADMIN]:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    approvals = db.query(Approval).filter(Approval.travel_request_id == request_id).all()
    return approvals
