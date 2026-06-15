from pathlib import Path

from rag_business_assistant.pipeline import RAGBusinessAssistant


def test_pipeline_answers_with_citation(tmp_path: Path):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "policy.md").write_text(
        "Urgent escalations require support lead and product lead approval.",
        encoding="utf-8",
    )

    assistant = RAGBusinessAssistant(str(docs), chunk_size=40, overlap=0, top_k=2)
    answer = assistant.ask("What approval is needed for urgent escalations?")

    assert "support lead" in answer.answer.lower()
    assert answer.citations

