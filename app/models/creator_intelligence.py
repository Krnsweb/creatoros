from sqlalchemy import Column, Float, Integer, String, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from app.database import Base


class CreatorIntelligence(Base):
    __tablename__ = "creator_intelligence"

    creator_id = Column(
        UUID(as_uuid=True),
        ForeignKey("creator_profiles.id", ondelete="CASCADE"),
        primary_key=True,
    )
    computed_at = Column(DateTime(timezone=True), server_default=func.now())

    # GEOGRAPHY (G1–G5)
    tier1_pct = Column(Float, nullable=True)
    tier2_pct = Column(Float, nullable=True)
    tier3_pct = Column(Float, nullable=True)
    top_cities = Column(JSONB, nullable=True)
    top_languages = Column(JSONB, nullable=True)
    top_states = Column(JSONB, nullable=True)
    urban_index = Column(Float, nullable=True)
    purchasing_power = Column(Integer, nullable=True)
    purchasing_label = Column(String(20), nullable=True)

    # DEMOGRAPHICS (D1–D3)
    age_distribution = Column(JSONB, nullable=True)
    gender_split = Column(JSONB, nullable=True)
    peak_hours = Column(JSONB, nullable=True)

    # PERFORMANCE (P1–P8)
    engagement_rate = Column(Float, nullable=True)
    engagement_percentile = Column(Float, nullable=True)
    avg_reach_per_post = Column(Float, nullable=True)
    avg_reach_rate = Column(Float, nullable=True)
    avg_saves_rate = Column(Float, nullable=True)
    avg_shares_rate = Column(Float, nullable=True)
    comment_quality = Column(Integer, nullable=True)
    story_completion = Column(Float, nullable=True)
    video_view_rate = Column(Float, nullable=True)

    # GROWTH (T1–T2)
    weekly_growth_rate = Column(Float, nullable=True)
    trend_status = Column(String(15), nullable=True)
    trend_velocity = Column(Float, nullable=True)

    # AUDIENCE QUALITY (Q1–Q3)
    fake_follower_est = Column(Float, nullable=True)
    credibility_score = Column(Integer, nullable=True)

    # BRAND SAFETY (S1–S2)
    asci_score = Column(Integer, nullable=True)
    asci_violations = Column(Integer, nullable=True)
    sponsorship_freq = Column(Float, nullable=True)

    # CONTENT (C1–C2)
    consistency_score = Column(Integer, nullable=True)
    niche_purity = Column(Float, nullable=True)

    # PSYCHOGRAPHIC (PSY1–PSY4)
    generation_profile = Column(JSONB, nullable=True)
    value_orientation = Column(JSONB, nullable=True)
    lifestyle_clusters = Column(JSONB, nullable=True)
    purchase_intent = Column(Integer, nullable=True)

    # MATCHING
    brand_fit_scores = Column(JSONB, nullable=True)
    cis_score = Column(Integer, nullable=True)
    cis_band = Column(String(5), nullable=True)