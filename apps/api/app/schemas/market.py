from datetime import date
from typing import Optional

from pydantic import BaseModel


class MarketDiagnosisResponse(BaseModel):
    trade_date: date
    market_phase: Optional[str] = None
    phase_confidence: Optional[float] = None
    capital_type: Optional[str] = None
    recommended_strategy_mode: Optional[str] = None

