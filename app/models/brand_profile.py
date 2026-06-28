from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base


class BrandProfile(Base):
    __tablename__ = "brand_profiles"

    id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    brand_name = Column(String(150), nullable=False)
    industry = Column(String(60), nullable=True)
    website = Column(String(255), nullable=True)
    gstin = Column(String(15), nullable=True)
    verified = Column(Boolean, default=False)
    subscription_tier = Column(String(20), default="free")
    subscription_expires_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", backref="brand_profile")