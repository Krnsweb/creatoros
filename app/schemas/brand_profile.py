import uuid
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class BrandProfileCreate(BaseModel):
    brand_name: str
    industry: Optional[str] = None
    website: Optional[str] = None
    gstin: Optional[str] = None


class BrandProfileUpdate(BaseModel):
    brand_name: Optional[str] = None
    industry: Optional[str] = None
    website: Optional[str] = None
    gstin: Optional[str] = None


class BrandProfileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    brand_name: str
    industry: Optional[str]
    website: Optional[str]
    gstin: Optional[str]
    verified: bool
    subscription_tier: str
    subscription_expires_at: Optional[datetime]
    created_at: datetime