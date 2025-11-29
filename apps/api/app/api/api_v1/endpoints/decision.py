from fastapi import APIRouter
from app.services.decision_engine import decision_engine
from app.models.event import Event

router = APIRouter()

@router.post("/analyze")
async def analyze_event(event: Event):
    return await decision_engine.analyze_event(event)
