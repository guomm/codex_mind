from fastapi import APIRouter

from app.schemas.annotations import ManualAnnotationPayload
from app.schemas.common import MessageResponse

router = APIRouter()


@router.get("")
def list_annotations() -> MessageResponse:
    return MessageResponse(message="annotation listing is not implemented yet")


@router.post("")
def create_annotation(payload: ManualAnnotationPayload) -> MessageResponse:
    return MessageResponse(message="annotation creation is not implemented yet", detail=payload.dict())


@router.put("/{annotation_id}")
def update_annotation(annotation_id: int, payload: ManualAnnotationPayload) -> MessageResponse:
    return MessageResponse(
        message="annotation update is not implemented yet",
        detail={"annotation_id": annotation_id, "payload": payload.dict()},
    )

