from fastapi import APIRouter
from pydantic import BaseModel
from app.services.orchestrator import orchestrator

router = APIRouter()

class WorkflowRequest(BaseModel):
    workflow_id: str
    context: dict = {}

@router.post("/trigger")
async def trigger_workflow(request: WorkflowRequest):
    return await orchestrator.trigger_workflow(request.workflow_id, request.context)
