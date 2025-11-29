from fastapi import APIRouter
from app.api.api_v1.endpoints import rag, decision, workflows, monitoring

api_router = APIRouter()

api_router.include_router(rag.router, prefix="/rag", tags=["rag"])
api_router.include_router(decision.router, prefix="/decision", tags=["decision"])
api_router.include_router(workflows.router, prefix="/workflows", tags=["workflows"])
api_router.include_router(monitoring.router, prefix="/monitoring", tags=["monitoring"])
