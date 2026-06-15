import argparse

from .evaluator import evaluate, load_eval_cases, write_eval_csv
from .pipeline import RAGBusinessAssistant
from .report import write_answer_json, write_markdown_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Local RAG assistant for business document question answering."
    )
    parser.add_argument("--documents", default="data/sample_documents")
    parser.add_argument(
        "--question",
        default="What is the approval process for urgent customer escalations?",
    )
    parser.add_argument("--eval-file", default="data/eval_questions.csv")
    parser.add_argument("--answer-json", default="outputs/answer.json")
    parser.add_argument("--eval-csv", default="outputs/eval_results.csv")
    parser.add_argument("--report", default="outputs/report.md")
    parser.add_argument("--chunk-size", type=int, default=120)
    parser.add_argument("--overlap", type=int, default=25)
    parser.add_argument("--top-k", type=int, default=4)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    assistant = RAGBusinessAssistant(
        documents_path=args.documents,
        chunk_size=args.chunk_size,
        overlap=args.overlap,
        top_k=args.top_k,
    )
    answer = assistant.ask(args.question)
    eval_cases = load_eval_cases(args.eval_file)
    eval_results = evaluate(assistant, eval_cases)

    write_answer_json(answer, args.answer_json)
    write_eval_csv(eval_results, args.eval_csv)
    write_markdown_report(
        answer,
        eval_results,
        args.report,
        document_count=assistant.document_count,
        chunk_count=assistant.chunk_count,
    )

    print(answer.answer)
    print(f"Saved answer JSON: {args.answer_json}")
    print(f"Saved eval CSV: {args.eval_csv}")
    print(f"Saved report: {args.report}")

