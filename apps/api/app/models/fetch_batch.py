from sqlalchemy import Column, Date, DateTime, Integer, String, Text

from app.db.base import Base
from app.models.mixins import IdMixin, TimestampMixin


class DataFetchBatch(IdMixin, TimestampMixin, Base):
    __tablename__ = "data_fetch_batches"

    source = Column(String(64), nullable=False)
    data_type = Column(String(64), nullable=False)
    trade_date = Column(Date, nullable=True)
    endpoint = Column(String(255), nullable=True)
    started_at = Column(DateTime, nullable=True)
    finished_at = Column(DateTime, nullable=True)
    status = Column(String(32), nullable=False, default="pending")
    row_count = Column(Integer, nullable=False, default=0)
    error_message = Column(Text, nullable=True)
    quality_report = Column(Text, nullable=True)

