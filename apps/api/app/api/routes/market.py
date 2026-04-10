from fastapi import APIRouter

from app.schemas.common import MessageResponse

router = APIRouter()


@router.get("/snapshot")
def get_market_snapshot(trade_date: str) -> MessageResponse:
    return MessageResponse(message="market snapshot is not implemented yet", detail={"trade_date": trade_date})


@router.get("/diagnosis")
def get_market_diagnosis(trade_date: str) -> MessageResponse:
    return MessageResponse(message="market diagnosis is not implemented yet", detail={"trade_date": trade_date})


@router.get("/events")
def get_market_events(start_date: str, end_date: str) -> MessageResponse:
    return MessageResponse(
        message="market events are not implemented yet",
        detail={"start_date": start_date, "end_date": end_date},
    )

