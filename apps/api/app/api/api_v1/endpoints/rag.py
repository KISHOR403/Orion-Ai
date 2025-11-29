from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.rag_service import rag_service

router = APIRouter()

class IngestRequest(BaseModel):
    content: str
    metadata: dict = {}

class SearchRequest(BaseModel):
    query: str
    k: int = 3

@router.post("/ingest")
async def ingest_document(request: IngestRequest):
    return await rag_service.ingest_document(request.content, request.metadata)

@router.post("/search")
async def search_documents(request: SearchRequest):
    return await rag_service.search(request.query, request.k)
