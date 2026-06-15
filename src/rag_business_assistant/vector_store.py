from typing import List, Optional, Tuple

from .embeddings import HashingEmbeddingModel, cosine_similarity
from .models import Chunk, SearchResult


class InMemoryVectorStore:
    def __init__(self, embedding_model: Optional[HashingEmbeddingModel] = None) -> None:
        self.embedding_model = embedding_model or HashingEmbeddingModel()
        self._items: List[Tuple[Chunk, List[float]]] = []

    def add_chunks(self, chunks: List[Chunk]) -> None:
        for chunk in chunks:
            self._items.append((chunk, self.embedding_model.embed(chunk.text)))

    def search(self, query: str, top_k: int = 4) -> List[SearchResult]:
        if top_k <= 0:
            raise ValueError("top_k must be positive")

        query_vector = self.embedding_model.embed(query)
        scored = [
            SearchResult(chunk=chunk, score=cosine_similarity(query_vector, vector))
            for chunk, vector in self._items
        ]
        scored.sort(key=lambda result: result.score, reverse=True)
        return [result for result in scored[:top_k] if result.score > 0]

    def __len__(self) -> int:
        return len(self._items)
