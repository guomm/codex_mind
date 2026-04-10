from sqlalchemy import Boolean, Column, Integer, String, Text

from app.db.base import Base
from app.models.mixins import IdMixin, TimestampMixin


class DataSource(IdMixin, TimestampMixin, Base):
    __tablename__ = "data_sources"

    name = Column(String(64), nullable=False, unique=True)
    data_type = Column(String(64), nullable=False)
    priority = Column(Integer, nullable=False, default=100)
    enabled = Column(Boolean, nullable=False, default=True)
    requires_login = Column(Boolean, nullable=False, default=False)
    fetch_frequency = Column(String(64), nullable=True)
    default_fetch_time = Column(String(16), nullable=True)
    retry_count = Column(Integer, nullable=False, default=1)
    supports_backfill = Column(Boolean, nullable=False, default=False)
    field_mapping = Column(Text, nullable=True)
    notes = Column(Text, nullable=True)

