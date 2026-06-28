from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.models.brand_profile import BrandProfile
from app.schemas.brand_profile import (
    BrandProfileCreate,
    BrandProfileUpdate,
    BrandProfileResponse,
)
from app.api.auth import get_current_user

router = APIRouter(prefix="/brands", tags=["brands"])


@router.post("/me", response_model=BrandProfileResponse, status_code=status.HTTP_201_CREATED)
def create_my_brand(
    payload: BrandProfileCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.user_type != "brand":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only brand accounts can create a brand profile.",
        )

    existing = db.query(BrandProfile).filter(BrandProfile.id == current_user.id).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="You already have a brand profile. Use PATCH to update it.",
        )

    profile = BrandProfile(id=current_user.id, **payload.model_dump())
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


@router.get("/me", response_model=BrandProfileResponse)
def get_my_brand(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    profile = db.query(BrandProfile).filter(BrandProfile.id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="You haven't created a brand profile yet.")
    return profile


@router.patch("/me", response_model=BrandProfileResponse)
def update_my_brand(
    payload: BrandProfileUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    profile = db.query(BrandProfile).filter(BrandProfile.id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="You haven't created a brand profile yet.")

    updates = payload.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(profile, field, value)

    db.commit()
    db.refresh(profile)
    return profile