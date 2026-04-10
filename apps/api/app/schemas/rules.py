from typing import Optional

from pydantic import BaseModel


class RecalculateRequest(BaseModel):
    start_date: str
    end_date: str


class RuleSetResponse(BaseModel):
    id: int
    name: str
    version: int
    is_active: bool

    class Config:
        orm_mode = True


class RuleDefinitionPayload(BaseModel):
    group_name: str
    name: str
    enabled: bool = True
    weight: float = 1.0
    input_metrics: Optional[str] = None
    condition_expr: str
    output_field: str
    effect_expr: str
    notes: Optional[str] = None

