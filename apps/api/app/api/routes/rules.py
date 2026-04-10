from fastapi import APIRouter

from app.schemas.common import MessageResponse
from app.schemas.rules import RecalculateRequest

router = APIRouter()


@router.get("/sets")
def list_rule_sets() -> MessageResponse:
    return MessageResponse(message="rule set listing is not implemented yet")


@router.post("/sets")
def create_rule_set() -> MessageResponse:
    return MessageResponse(message="rule set creation is not implemented yet")


@router.get("/sets/{rule_set_id}")
def get_rule_set(rule_set_id: int) -> MessageResponse:
    return MessageResponse(message="rule set detail is not implemented yet", detail={"rule_set_id": rule_set_id})


@router.post("/sets/{rule_set_id}/activate")
def activate_rule_set(rule_set_id: int) -> MessageResponse:
    return MessageResponse(message="rule set activation is not implemented yet", detail={"rule_set_id": rule_set_id})


@router.post("/recalculate")
def recalculate(payload: RecalculateRequest) -> MessageResponse:
    return MessageResponse(message="recalculation is not implemented yet", detail=payload.dict())

