import uuid
from datetime import datetime
from typing import Optional, Literal
from pydantic import BaseModel, ConfigDict


class CreatorProfileCreate(BaseModel):
    display_name: Optional[str] = None
    niche: Optional[str] = None
    bio: Optional[str] = None
    ig_handle: Optional[str] = None
    yt_handle: Optional[str] = None
    primary_platform: Optional[Literal["instagram", "youtube", "both"]] = None
    open_to_collabs: bool = True
    rate_reel: Optional[int] = None
    rate_story: Optional[int] = None
    rate_post: Optional[int] = None
    rate_yt_short: Optional[int] = None
    revision_policy: Optional[Literal["1_free", "2_free", "paid"]] = None
    turnaround_days: int = 7
    exclusivity_open: bool = True


class CreatorProfileUpdate(BaseModel):
    display_name: Optional[str] = None
    niche: Optional[str] = None
    bio: Optional[str] = None
    ig_handle: Optional[str] = None
    yt_handle: Optional[str] = None
    primary_platform: Optional[Literal["instagram", "youtube", "both"]] = None
    open_to_collabs: Optional[bool] = None
    rate_reel: Optional[int] = None
    rate_story: Optional[int] = None
    rate_post: Optional[int] = None
    rate_yt_short: Optional[int] = None
    revision_policy: Optional[Literal["1_free", "2_free", "paid"]] = None
    turnaround_days: Optional[int] = None
    exclusivity_open: Optional[bool] = None


class CreatorProfileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    display_name: Optional[str]
    niche: Optional[str]
    bio: Optional[str]
    ig_handle: Optional[str]
    yt_handle: Optional[str]
    primary_platform: Optional[str]
    followers_ig: int
    followers_yt: int
    open_to_collabs: bool
    rate_reel: Optional[int]
    rate_story: Optional[int]
    rate_post: Optional[int]
    rate_yt_short: Optional[int]
    revision_policy: Optional[str]
    turnaround_days: int
    exclusivity_open: bool
    last_synced: Optional[datetime]
    created_at: datetime