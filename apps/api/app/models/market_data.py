from sqlalchemy import Boolean, Column, Date, Float, Integer, String, Text, UniqueConstraint

from app.db.base import Base
from app.models.mixins import IdMixin, TimestampMixin


class StockDailyBar(IdMixin, TimestampMixin, Base):
    __tablename__ = "stock_daily_bars"
    __table_args__ = (UniqueConstraint("trade_date", "stock_code", "source", name="uq_stock_daily_source"),)

    trade_date = Column(Date, nullable=False, index=True)
    stock_code = Column(String(16), nullable=False, index=True)
    stock_name = Column(String(64), nullable=True)
    open_price = Column(Float, nullable=True)
    high_price = Column(Float, nullable=True)
    low_price = Column(Float, nullable=True)
    close_price = Column(Float, nullable=True)
    pct_change = Column(Float, nullable=True)
    amount = Column(Float, nullable=True)
    volume = Column(Float, nullable=True)
    turnover_rate = Column(Float, nullable=True)
    float_market_cap = Column(Float, nullable=True)
    total_market_cap = Column(Float, nullable=True)
    is_limit_up = Column(Boolean, nullable=False, default=False)
    is_limit_down = Column(Boolean, nullable=False, default=False)
    is_suspended = Column(Boolean, nullable=False, default=False)
    source = Column(String(64), nullable=False)
    fetch_batch_id = Column(Integer, nullable=True)


class IndexDailyBar(IdMixin, TimestampMixin, Base):
    __tablename__ = "index_daily_bars"
    __table_args__ = (UniqueConstraint("trade_date", "index_code", "source", name="uq_index_daily_source"),)

    trade_date = Column(Date, nullable=False, index=True)
    index_code = Column(String(32), nullable=False, index=True)
    index_name = Column(String(64), nullable=True)
    open_price = Column(Float, nullable=True)
    high_price = Column(Float, nullable=True)
    low_price = Column(Float, nullable=True)
    close_price = Column(Float, nullable=True)
    pct_change = Column(Float, nullable=True)
    amount = Column(Float, nullable=True)
    volume = Column(Float, nullable=True)
    source = Column(String(64), nullable=False)
    fetch_batch_id = Column(Integer, nullable=True)


class LimitUpRecord(IdMixin, TimestampMixin, Base):
    __tablename__ = "limit_up_records"
    __table_args__ = (UniqueConstraint("trade_date", "stock_code", "source", name="uq_limit_up_source"),)

    trade_date = Column(Date, nullable=False, index=True)
    stock_code = Column(String(16), nullable=False, index=True)
    stock_name = Column(String(64), nullable=True)
    first_limit_time = Column(String(16), nullable=True)
    last_limit_time = Column(String(16), nullable=True)
    seal_amount = Column(Float, nullable=True)
    broken_count = Column(Integer, nullable=True)
    chain_board_count = Column(Integer, nullable=True)
    limit_up_reason = Column(Text, nullable=True)
    theme_name = Column(String(128), nullable=True)
    source = Column(String(64), nullable=False)
    fetch_batch_id = Column(Integer, nullable=True)


class StockThemeMapping(IdMixin, TimestampMixin, Base):
    __tablename__ = "stock_theme_mappings"
    __table_args__ = (
        UniqueConstraint("trade_date", "stock_code", "theme_name", "source", name="uq_stock_theme_source"),
    )

    trade_date = Column(Date, nullable=False, index=True)
    stock_code = Column(String(16), nullable=False, index=True)
    stock_name = Column(String(64), nullable=True)
    theme_name = Column(String(128), nullable=False, index=True)
    theme_source = Column(String(64), nullable=True)
    is_primary = Column(Boolean, nullable=False, default=False)
    source = Column(String(64), nullable=False)
    fetch_batch_id = Column(Integer, nullable=True)


class DailyMarketSnapshot(IdMixin, TimestampMixin, Base):
    __tablename__ = "daily_market_snapshots"
    __table_args__ = (UniqueConstraint("trade_date", name="uq_daily_market_snapshot"),)

    trade_date = Column(Date, nullable=False, index=True)
    index_summary = Column(Text, nullable=True)
    total_amount = Column(Float, nullable=True)
    limit_up_count = Column(Integer, nullable=True)
    limit_down_count = Column(Integer, nullable=True)
    first_limit_up_count = Column(Integer, nullable=True)
    second_board_count = Column(Integer, nullable=True)
    high_board_count = Column(Integer, nullable=True)
    chain_height = Column(Integer, nullable=True)
    broken_limit_up_rate = Column(Float, nullable=True)
    up_count = Column(Integer, nullable=True)
    down_count = Column(Integer, nullable=True)
    limit_10cm_count = Column(Integer, nullable=True)
    limit_20cm_count = Column(Integer, nullable=True)
    promotion_rate = Column(Float, nullable=True)
    emotion_temperature = Column(Float, nullable=True)
    data_completeness_score = Column(Float, nullable=True)

