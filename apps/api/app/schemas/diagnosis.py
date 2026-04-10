from datetime import date
from typing import Optional

from pydantic import BaseModel


class DiagnosisRunResponse(BaseModel):
    id: int
    run_type: str
    start_trade_date: Optional[date] = None
    end_trade_date: Optional[date] = None
    status: str

    class Config:
        orm_mode = True

