import csv
from pathlib import Path
from typing import List

from .models import EvalCase, EvalResult
from .pipeline import RAGBusinessAssistant


def load_eval_cases(path: str) -> List[EvalCase]:
    cases: List[EvalCase] = []
    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            keywords = [
                item.strip().lower()
                for item in row["expected_keywords"].split("|")
                if item.strip()
            ]
            cases.append(EvalCase(question=row["question"].strip(), expected_keywords=keywords))
    return cases


def evaluate(assistant: RAGBusinessAssistant, cases: List[EvalCase]) -> List[EvalResult]:
    results: List[EvalResult] = []
    for case in cases:
        answer = assistant.ask(case.question)
        answer_lower = answer.answer.lower()
        missing = [keyword for keyword in case.expected_keywords if keyword not in answer_lower]
        coverage = 1.0
        if case.expected_keywords:
            coverage = (len(case.expected_keywords) - len(missing)) / len(case.expected_keywords)
        results.append(
            EvalResult(
                question=case.question,
                answer=answer.answer,
                citations=answer.citations,
                keyword_coverage=coverage,
                missing_keywords=missing,
            )
        )
    return results


def write_eval_csv(results: List[EvalResult], path: str) -> None:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "question",
                "keyword_coverage",
                "missing_keywords",
                "citations",
                "answer",
            ],
        )
        writer.writeheader()
        for result in results:
            writer.writerow(
                {
                    "question": result.question,
                    "keyword_coverage": f"{result.keyword_coverage:.2f}",
                    "missing_keywords": "|".join(result.missing_keywords),
                    "citations": "|".join(result.citations),
                    "answer": result.answer,
                }
            )

