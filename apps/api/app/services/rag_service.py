from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.text_splitter import CharacterTextSplitter
from langchain.schema import Document
import os

class RAGService:
    def __init__(self):
        # Initialize with a local model to avoid API keys for now
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.db = Chroma(embedding_function=self.embeddings, persist_directory="./chroma_db")

    async def ingest_document(self, content: str, metadata: dict):
        text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
        texts = text_splitter.split_text(content)
        docs = [Document(page_content=t, metadata=metadata) for t in texts]
        self.db.add_documents(docs)
        # self.db.persist() # Chroma 0.4+ persists automatically
        return {"status": "ingested", "chunks": len(docs)}

    async def search(self, query: str, k: int = 3):
        results = self.db.similarity_search(query, k=k)
        return [{"content": doc.page_content, "metadata": doc.metadata} for doc in results]

rag_service = RAGService()
