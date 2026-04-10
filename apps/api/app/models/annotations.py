from sqlalchemy import Column, Date, Float, String, Text

from app.db.base import Base
from app.models.mixins import IdMixin, TimestampMixin


class ManualAnnotation(IdMixin, TimestampMixin, Base):
    __tablename__ = "manual_annotations"

    trade_date = Column(Date, nullable=False, index=True)
    annotation_type = Column(String(64), nullable=False, index=True)
    object_type = Column(String(64), nullable=False)
    object_key = Column(String(128), nullable=False, index=True)
    annotation_value = Column(Text, nullable=False)
    confidence = Column(Float, nullable=True)
    notes = Column(Text, nullable=True)

