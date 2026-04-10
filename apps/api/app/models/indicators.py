from sqlalchemy import Column, Date, Float, Integer, String, Text, UniqueConstraint

from app.db.base import Base
from app.models.mixins import IdMixin, TimestampMixin


class DerivedIndicator(IdMixin, TimestampMixin, Base):
    __tablename__ = "derived_indicators"
    __table_args__ = (
        UniqueConstraint("trade_date", "indicator_name", "diagnosis_run_id", name="uq_indicator_run"),
    )

    trade_date = Column(Date, nullable=False, index=True)
    indicator_name = Column(String(128), nullable=False, index=True)
    indicator_group = Column(String(64), nullable=False)
    indicator_value = Column(Float, nullable=True)
    indicator_text = Column(String(255), nullable=True)
    indicator_unit = Column(String(32), nullable=True)
    data_completeness_score = Column(Float, nullable=True)
    diagnosis_run_id = Column(Integer, nullable=True)
    notes = Column(Text, nullable=True)

