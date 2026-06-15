from .chunker import chunk_documents
from .generator import ExtractiveAnswerGenerator
from .loader import load_documents
from .models import Answer
from .vector_store import InMemoryVectorStore


class RAGBusinessAssistant:
    def __init__(
        self,
        documents_path: str,
        chunk_size: int = 120,
        overlap: int = 25,
        top_k: int = 4,
    ) -> None:
        self.documents_path = documents_path
        self.chunk_size = chunk_size
        self.overlap = overlap
        self.top_k = top_k
        self.store = InMemoryVectorStore()
        self.generator = ExtractiveAnswerGenerator()
        self.document_count = 0
        self.chunk_count = 0

    def build_index(self) -> None:
        documents = load_documents(self.documents_path)
        chunks = chunk_documents(documents, chunk_size=self.chunk_size, overlap=self.overlap)
        self.store.add_chunks(chunks)
        self.document_count = len(documents)
        self.chunk_count = len(chunks)

    def ask(self, question: str) -> Answer:
        if len(self.store) == 0:
            self.build_index()
        contexts = self.store.search(question, top_k=self.top_k)
        return self.generator.generate(question, contexts)

