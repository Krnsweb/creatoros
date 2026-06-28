import uuid
from sqlalchemy import Column, String, Boolean, Text, Integer, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base


class CreatorProfile(Base):
    __tablename__ = "creator_profiles"

    id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    display_name = Column(String(100), nullable=True)
    niche = Column(String(80), nullable=True)
    bio = Column(Text, nullable=True)
    ig_handle = Column(String(60), nullable=True)
    yt_handle = Column(String(60), nullable=True)
    primary_platform = Column(String(20), nullable=True)
    followers_ig = Column(Integer, default=0)
    followers_yt = Column(Integer, default=0)
    open_to_collabs = Column(Boolean, default=True)
    rate_reel = Column(Integer, nullable=True)
    rate_story = Column(Integer, nullable=True)
    rate_post = Column(Integer, nullable=True)
    rate_yt_short = Column(Integer, nullable=True)
    revision_policy = Column(String(20), nullable=True)
    turnaround_days = Column(Integer, default=7)
    exclusivity_open = Column(Boolean, default=True)
    last_synced = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", backref="creator_profile")