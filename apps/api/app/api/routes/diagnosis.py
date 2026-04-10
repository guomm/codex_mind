from fastapi import APIRouter

from app.schemas.common import MessageResponse

router = APIRouter()


@router.get("/runs")
def list_diagnosis_runs() -> MessageResponse:
    return MessageResponse(message="diagnosis run listing is not implemented yet")


@router.get("/runs/{run_id}")
def get_diagnosis_run(run_id: int) -> MessageResponse:
    return MessageResponse(message="diagnosis run detail is not implemented yet", detail={"run_id": run_id})


@router.get("/explanations")
def get_diagnosis_explanations(trade_date: str, module: str = "") -> MessageResponse:
    return MessageResponse(
        message="diagnosis explanations are not implemented yet",
        detail={"trade_date": trade_date, "module": module},
    )


@router.get("/diff")
def get_diagnosis_diff(run_id: int) -> MessageResponse:
    return MessageResponse(message="diagnosis diff is not implemented yet", detail={"run_id": run_id})

