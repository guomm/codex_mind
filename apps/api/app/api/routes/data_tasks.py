from fastapi import APIRouter

from app.schemas.common import MessageResponse

router = APIRouter()


@router.get("/runs")
def list_data_task_runs() -> MessageResponse:
    return MessageResponse(message="data task run listing is not implemented yet")


@router.get("/runs/{run_id}")
def get_data_task_run(run_id: int) -> MessageResponse:
    return MessageResponse(message="data task run detail is not implemented yet", detail={"run_id": run_id})


@router.post("/run/{task_name}")
def run_data_task(task_name: str) -> MessageResponse:
    return MessageResponse(message="manual data task trigger is not implemented yet", detail={"task_name": task_name})

