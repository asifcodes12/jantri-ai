from fastapi import APIRouter, Depends

from app.api.dependencies import get_service
from app.domain.models import BirthInput, Chart, Reading, ReadingRequest
from app.services.reading_service import ReadingService

router = APIRouter()


@router.get("/health")
def health() -> dict:
    return {"status": "ok"}


@router.post("/chart", response_model=Chart)
def chart(birth: BirthInput, service: ReadingService = Depends(get_service)) -> Chart:
    return service.chart(birth)


@router.post("/reading", response_model=Reading)
def reading(request: ReadingRequest, service: ReadingService = Depends(get_service)) -> Reading:
    return service.read(request)
