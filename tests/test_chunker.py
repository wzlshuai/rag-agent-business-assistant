from rag_business_assistant.chunker import chunk_document
from rag_business_assistant.models import Document


def test_chunk_document_uses_overlap():
    document = Document(source="sample.txt", text=" ".join(f"word{i}" for i in range(20)))

    chunks = chunk_document(document, chunk_size=10, overlap=2)

    assert len(chunks) == 3
    assert chunks[0].start_word == 0
    assert chunks[1].start_word == 8
    assert chunks[0].source == "sample.txt"

