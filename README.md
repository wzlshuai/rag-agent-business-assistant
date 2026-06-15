# RAG Agent Business Assistant

A lightweight local RAG assistant for business document question answering, source citation, and simple evaluation.

This project is designed as an AI Engineering Intern portfolio MVP. It shows the full shape of a practical RAG workflow without requiring an API key: document loading, chunking, local embeddings, retrieval, answer generation, citations, evaluation, and a FastAPI entry point.

## Features

- Load local `.md`, `.markdown`, and `.txt` business documents.
- Optional `.pdf` loading when `pypdf` is installed.
- Split documents into overlapping chunks.
- Build deterministic local hash embeddings.
- Retrieve relevant chunks with cosine similarity.
- Generate extractive answers with source citations.
- Export answer JSON, evaluation CSV, and Markdown report.
- Run a simple keyword-based eval set.
- Provide an optional FastAPI `/ask` endpoint.
- Run offline with no API key.

## Why This Project

Many AI application internships do not require training a large model from scratch. They require the ability to turn messy business knowledge into a working tool that can:

1. Read internal documents.
2. Retrieve relevant context.
3. Answer user questions.
4. Show citations for verification.
5. Evaluate failures and improve the workflow.

This project demonstrates that loop in a small, inspectable Python codebase.

## Quick Start

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python main.py --documents data/sample_documents --question "What approvals are needed for urgent customer escalations?"
```

Run tests:

```bash
pytest
```

## Example Outputs

After running the sample command, the assistant writes:

- `outputs/answer.json`
- `outputs/eval_results.csv`
- `outputs/report.md`

Example answer style:

```text
If the escalation affects revenue, compliance, or a public launch, the case requires approval from the support lead and the product lead. [customer_escalation_policy.md:1]
```

## FastAPI Mode

```bash
uvicorn rag_business_assistant.api:app --reload
```

Example request:

```bash
curl -X POST http://127.0.0.1:8000/ask ^
  -H "Content-Type: application/json" ^
  -d "{\"question\":\"What does IT prepare for a new hire?\"}"
```

## Project Structure

```text
rag-agent-business-assistant/
  README.md
  main.py
  requirements.txt
  pyproject.toml
  data/
    eval_questions.csv
    sample_documents/
      customer_escalation_policy.md
      expense_policy.md
      onboarding_handbook.txt
      security_data_policy.md
  outputs/
    .gitkeep
  src/
    rag_business_assistant/
      api.py
      chunker.py
      cli.py
      embeddings.py
      evaluator.py
      generator.py
      loader.py
      models.py
      pipeline.py
      report.py
      text_utils.py
      vector_store.py
  tests/
    test_chunker.py
    test_pipeline.py
    test_retrieval.py
```

## Resume Bullets

- Built a local RAG business assistant in Python that loads business documents, chunks text, creates deterministic hash embeddings, retrieves relevant context, generates cited answers, and exports JSON/CSV/Markdown artifacts.
- Added a lightweight evaluation workflow with keyword coverage scoring and citation tracking to analyze answer quality, retrieval misses, and hallucination risk before introducing production LLM APIs.
- Implemented a FastAPI `/ask` endpoint and CLI workflow, demonstrating how an AI prototype can be packaged as an internal business tool.

## Roadmap

- Add OpenAI / DeepSeek / Qwen embedding and chat clients through environment variables.
- Add Streamlit UI for non-technical business users.
- Add persistent vector store support.
- Add PDF parsing to default requirements if PDF-heavy usage becomes important.
- Add richer evaluation metrics for citation accuracy and answer faithfulness.

## Notes

The default local embedding and answer generator are intentionally simple. They are used to make the project runnable without credentials and to demonstrate RAG architecture. For production use, replace them with a real embedding model, stronger reranking, access control, monitoring, and formal evaluation.

