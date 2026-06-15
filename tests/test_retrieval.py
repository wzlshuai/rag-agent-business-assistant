from rag_business_assistant.chunker import chunk_documents
from rag_business_assistant.models import Document
from rag_business_assistant.vector_store import InMemoryVectorStore


def test_vector_store_returns_relevant_chunk():
    documents = [
        Document(source="expense.md", text="Receipt and manager approval are required."),
        Document(source="security.md", text="Access tokens must be protected."),
    ]
    chunks = chunk_documents(documents, chunk_size=20, overlap=0)
    store = InMemoryVectorStore()
    store.add_chunks(chunks)

    results = store.search("What needs manager approval?", top_k=1)

    assert results
    assert results[0].chunk.source == "expense.md"

