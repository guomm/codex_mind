from sqlalchemy import Boolean, Column, DateTime, Float, Integer, String, Text

from app.db.base import Base
from app.models.mixins import IdMixin, TimestampMixin


class RuleSet(IdMixin, TimestampMixin, Base):
    __tablename__ = "rule_sets"

    name = Column(String(128), nullable=False)
    version = Column(Integer, nullable=False, default=1)
    is_active = Column(Boolean, nullable=False, default=False)
    effective_at = Column(DateTime, nullable=True)
    notes = Column(Text, nullable=True)


class RuleDefinition(IdMixin, TimestampMixin, Base):
    __tablename__ = "rule_definitions"

    rule_set_id = Column(Integer, nullable=False, index=True)
    group_name = Column(String(64), nullable=False, index=True)
    name = Column(String(128), nullable=False)
    enabled = Column(Boolean, nullable=False, default=True)
    weight = Column(Float, nullable=False, default=1.0)
    input_metrics = Column(Text, nullable=True)
    condition_expr = Column(Text, nullable=False)
    output_field = Column(String(128), nullable=False)
    effect_expr = Column(Text, nullable=False)
    notes = Column(Text, nullable=True)

