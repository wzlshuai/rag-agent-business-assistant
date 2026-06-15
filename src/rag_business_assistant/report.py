import json
from pathlib import Path
from typing import List

from .models import Answer, EvalResult


def write_answer_json(answer: Answer, path: str) -> None:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "question": answer.question,
        "answer": answer.answer,
        "citations": answer.citations,
        "contexts": [
            {
                "chunk_id": item.chunk.chunk_id,
                "source": item.chunk.source,
                "score": round(item.score, 4),
                "text": item.chunk.text,
            }
            for item in answer.contexts
        ],
    }
    output.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def write_markdown_report(
    answer: Answer,
    eval_results: List[EvalResult],
    path: str,
    document_count: int,
    chunk_count: int,
) -> None:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)

    average_coverage = 0.0
    if eval_results:
        average_coverage = sum(item.keyword_coverage for item in eval_results) / len(eval_results)

    lines = [
        "# RAG Business Assistant Report",
        "",
        "## Index Summary",
        "",
        f"- Documents indexed: {document_count}",
        f"- Chunks indexed: {chunk_count}",
        "- Retrieval: local hashing embeddings + cosine similarity",
        "- Generation: extractive local answer generator with source citations",
        "",
        "## Sample Answer",
        "",
        f"**Question:** {answer.question}",
        "",
        answer.answer,
        "",
        "**Citations:** " + (", ".join(answer.citations) if answer.citations else "None"),
        "",
        "## Evaluation Summary",
        "",
        f"- Eval cases: {len(eval_results)}",
        f"- Average keyword coverage: {average_coverage:.2f}",
        "",
        "| Question | Coverage | Missing Keywords | Citations |",
        "| --- | ---: | --- | --- |",
    ]

    for result in eval_results:
        missing = ", ".join(result.missing_keywords) if result.missing_keywords else "None"
        citations = ", ".join(result.citations) if result.citations else "None"
        lines.append(
            f"| {result.question} | {result.keyword_coverage:.2f} | {missing} | {citations} |"
        )

    output.write_text("\n".join(lines) + "\n", encoding="utf-8")

