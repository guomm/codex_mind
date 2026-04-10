from sqlalchemy import Boolean, Column, Date, DateTime, Float, Integer, String, Text, UniqueConstraint

from app.db.base import Base
from app.models.mixins import IdMixin, TimestampMixin


class DiagnosisRun(IdMixin, TimestampMixin, Base):
    __tablename__ = "diagnosis_runs"

    run_type = Column(String(32), nullable=False)
    start_trade_date = Column(Date, nullable=True)
    end_trade_date = Column(Date, nullable=True)
    rule_set_id = Column(Integer, nullable=True)
    started_at = Column(DateTime, nullable=True)
    finished_at = Column(DateTime, nullable=True)
    status = Column(String(32), nullable=False, default="pending")
    affected_trade_days = Column(Integer, nullable=False, default=0)
    error_message = Column(Text, nullable=True)


class MarketDiagnosis(IdMixin, TimestampMixin, Base):
    __tablename__ = "market_diagnoses"
    __table_args__ = (UniqueConstraint("trade_date", "diagnosis_run_id", name="uq_market_diagnosis_run"),)

    trade_date = Column(Date, nullable=False, index=True)
    diagnosis_run_id = Column(Integer, nullable=True)
    rule_set_id = Column(Integer, nullable=True)
    market_phase = Column(String(64), nullable=True)
    phase_confidence = Column(Float, nullable=True)
    capital_type = Column(String(64), nullable=True)
    style_scores = Column(Text, nullable=True)
    primary_event_id = Column(Integer, nullable=True)
    recommended_strategy_mode = Column(String(128), nullable=True)
    data_completeness_score = Column(Float, nullable=True)
    diagnosis_version = Column(Integer, nullable=False, default=1)
    is_latest = Column(Boolean, nullable=False, default=True)
    review_notes = Column(Text, nullable=True)


class MarketEvent(IdMixin, TimestampMixin, Base):
    __tablename__ = "market_events"

    event_date = Column(Date, nullable=False, index=True)
    event_type = Column(String(64), nullable=False)
    event_source = Column(String(64), nullable=True)
    related_symbol = Column(String(128), nullable=True)
    confidence = Column(Float, nullable=True)
    is_manual_confirmed = Column(Boolean, nullable=False, default=False)
    is_manual_override = Column(Boolean, nullable=False, default=False)
    diagnosis_run_id = Column(Integer, nullable=True)
    notes = Column(Text, nullable=True)


class ThemeScore(IdMixin, TimestampMixin, Base):
    __tablename__ = "theme_scores"
    __table_args__ = (UniqueConstraint("trade_date", "theme_name", "diagnosis_run_id", name="uq_theme_score_run"),)

    trade_date = Column(Date, nullable=False, index=True)
    theme_name = Column(String(128), nullable=False, index=True)
    daily_strength = Column(Float, nullable=True)
    persistence_3d = Column(Float, nullable=True)
    persistence_5d = Column(Float, nullable=True)
    capacity_score = Column(Float, nullable=True)
    height_score = Column(Float, nullable=True)
    spread_score = Column(Float, nullable=True)
    lifecycle_stage = Column(String(64), nullable=True)
    diagnosis_run_id = Column(Integer, nullable=True)


class WatchlistCandidate(IdMixin, TimestampMixin, Base):
    __tablename__ = "watchlist_candidates"
    __table_args__ = (
        UniqueConstraint("trade_date", "stock_code", "diagnosis_run_id", name="uq_watchlist_candidate_run"),
    )

    trade_date = Column(Date, nullable=False, index=True)
    stock_code = Column(String(16), nullable=False, index=True)
    stock_name = Column(String(64), nullable=True)
    theme_name = Column(String(128), nullable=True)
    reason = Column(Text, nullable=True)
    market_phase = Column(String(64), nullable=True)
    capital_type = Column(String(64), nullable=True)
    style_match = Column(String(64), nullable=True)
    risk_tags = Column(Text, nullable=True)
    diagnosis_run_id = Column(Integer, nullable=True)


class DiagnosisExplanation(IdMixin, TimestampMixin, Base):
    __tablename__ = "diagnosis_explanations"

    diagnosis_run_id = Column(Integer, nullable=True, index=True)
    trade_date = Column(Date, nullable=False, index=True)
    module_name = Column(String(64), nullable=False)
    conclusion_field = Column(String(128), nullable=False)
    rule_id = Column(Integer, nullable=True)
    input_metric_name = Column(String(128), nullable=True)
    input_metric_value = Column(String(255), nullable=True)
    contribution_score = Column(Float, nullable=True)
    rule_description = Column(Text, nullable=True)
    final_score = Column(Float, nullable=True)


class DiagnosisDiff(IdMixin, TimestampMixin, Base):
    __tablename__ = "diagnosis_diffs"

    diagnosis_run_id = Column(Integer, nullable=False, index=True)
    trade_date = Column(Date, nullable=False, index=True)
    diff_type = Column(String(64), nullable=False)
    old_value = Column(Text, nullable=True)
    new_value = Column(Text, nullable=True)
    old_confidence = Column(Float, nullable=True)
    new_confidence = Column(Float, nullable=True)
    module_name = Column(String(64), nullable=True)

