from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.models.creator_profile import CreatorProfile
from app.schemas.creator_profile import (
    CreatorProfileCreate,
    CreatorProfileUpdate,
    CreatorProfileResponse,
)
from app.api.auth import get_current_user

router = APIRouter(prefix="/creators", tags=["creators"])


@router.post("/me", response_model=CreatorProfileResponse, status_code=status.HTTP_201_CREATED)
def create_my_profile(
    payload: CreatorProfileCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.user_type != "creator":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only creator accounts can create a creator profile.",
        )

    existing = db.query(CreatorProfile).filter(CreatorProfile.id == current_user.id).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="You already have a creator profile. Use PATCH to update it.",
        )

    profile = CreatorProfile(id=current_user.id, **payload.model_dump())
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


@router.get("/me", response_model=CreatorProfileResponse)
def get_my_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    profile = db.query(CreatorProfile).filter(CreatorProfile.id == current_user.id).first()
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="You haven't created a creator profile yet.",
        )
    return profile


@router.patch("/me", response_model=CreatorProfileResponse)
def update_my_profile(
    payload: CreatorProfileUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    profile = db.query(CreatorProfile).filter(CreatorProfile.id == current_user.id).first()
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="You haven't created a creator profile yet.",
        )

    updates = payload.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(profile, field, value)

    db.commit()
    db.refresh(profile)
    return profile


@router.get("/{creator_id}", response_model=CreatorProfileResponse)
def get_creator_profile(creator_id: str, db: Session = Depends(get_db)):
    profile = db.query(CreatorProfile).filter(CreatorProfile.id == creator_id).first()
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Creator profile not found.",
        )
    return profile