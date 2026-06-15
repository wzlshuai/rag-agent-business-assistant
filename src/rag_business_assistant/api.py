from typing import Optional

try:
    from fastapi import FastAPI
    from pydantic import BaseModel
except ImportError:  # pragma: no cover
    FastAPI = None  # type: ignore
    BaseModel = object  # type: ignore

from .pipeline import RAGBusinessAssistant


class AskRequest(BaseModel):  # type: ignore[misc]
    question: str
    documents_path: Optional[str] = "data/sample_documents"
    top_k: Optional[int] = 4


if FastAPI is not None:
    app = FastAPI(title="RAG Business Assistant")

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok"}

    @app.post("/ask")
    def ask(request: AskRequest) -> dict:
        assistant = RAGBusinessAssistant(
            documents_path=request.documents_path or "data/sample_documents",
            top_k=request.top_k or 4,
        )
        answer = assistant.ask(request.question)
        return {
            "question": answer.question,
            "answer": answer.answer,
            "citations": answer.citations,
            "contexts": [
                {
                    "chunk_id": result.chunk.chunk_id,
                    "source": result.chunk.source,
                    "score": result.score,
                    "text": result.chunk.text,
                }
                for result in answer.contexts
            ],
        }
else:  # pragma: no cover
    app = None

