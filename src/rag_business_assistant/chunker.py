from typing import List

from .models import Chunk, Document
from .text_utils import tokenize


def chunk_document(document: Document, chunk_size: int = 120, overlap: int = 25) -> List[Chunk]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0:
        raise ValueError("overlap cannot be negative")
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    words = document.text.split()
    if not words:
        return []

    chunks: List[Chunk] = []
    step = chunk_size - overlap
    start = 0
    index = 1

    while start < len(words):
        end = min(start + chunk_size, len(words))
        text = " ".join(words[start:end])
        if tokenize(text):
            chunks.append(
                Chunk(
                    chunk_id=f"{document.source}:{index}",
                    source=document.source,
                    text=text,
                    start_word=start,
                    end_word=end,
                )
            )
            index += 1
        if end == len(words):
            break
        start += step

    return chunks


def chunk_documents(
    documents: List[Document],
    chunk_size: int = 120,
    overlap: int = 25,
) -> List[Chunk]:
    chunks: List[Chunk] = []
    for document in documents:
        chunks.extend(chunk_document(document, chunk_size=chunk_size, overlap=overlap))
    return chunks

