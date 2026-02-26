from fastapi import APIRouter

from app.schemas.clinical import ClinicalAssistantRequest, ClinicalAssistantResponse
from app.services.clinical_assistant import ClinicalAssistantService

router = APIRouter()
service = ClinicalAssistantService()


@router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@router.post("/ai/clinical-assistant", response_model=ClinicalAssistantResponse)
async def clinical_assistant(payload: ClinicalAssistantRequest) -> ClinicalAssistantResponse:
    return await service.analyze(payload)
