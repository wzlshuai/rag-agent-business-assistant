from dataclasses import dataclass, field
from typing import Dict, List


@dataclass(frozen=True)
class Document:
    source: str
    text: str
    metadata: Dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    source: str
    text: str
    start_word: int
    end_word: int


@dataclass(frozen=True)
class SearchResult:
    chunk: Chunk
    score: float


@dataclass(frozen=True)
class Answer:
    question: str
    answer: str
    citations: List[str]
    contexts: List[SearchResult]


@dataclass(frozen=True)
class EvalCase:
    question: str
    expected_keywords: List[str]


@dataclass(frozen=True)
class EvalResult:
    question: str
    answer: str
    citations: List[str]
    keyword_coverage: float
    missing_keywords: List[str]

