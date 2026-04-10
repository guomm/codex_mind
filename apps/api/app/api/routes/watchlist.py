from fastapi import APIRouter

from app.schemas.common import MessageResponse

router = APIRouter()


@router.get("")
def get_watchlist(trade_date: str) -> MessageResponse:
    return MessageResponse(message="watchlist is not implemented yet", detail={"trade_date": trade_date})

