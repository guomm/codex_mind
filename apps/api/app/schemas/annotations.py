from typing import Optional

from pydantic import BaseModel


class ManualAnnotationPayload(BaseModel):
    trade_date: str
    annotation_type: str
    object_type: str
    object_key: str
    annotation_value: str
    confidence: Optional[float] = None
    notes: Optional[str] = None

