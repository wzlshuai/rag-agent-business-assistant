from typing import List

from .models import Answer, SearchResult
from .text_utils import keyword_overlap, split_sentences, tokenize, unique_preserve_order


ANSWER_INTENT_TERMS = {
    "approval",
    "approve",
    "approved",
    "require",
    "requires",
    "required",
    "need",
    "needed",
    "prepare",
    "include",
    "return",
    "verify",
    "submit",
    "review",
}


class ExtractiveAnswerGenerator:
    def generate(self, question: str, contexts: List[SearchResult]) -> Answer:
        if not contexts:
            return Answer(
                question=question,
                answer=(
                    "I could not find enough relevant information in the indexed "
                    "documents. Please add more source material or rephrase the question."
                ),
                citations=[],
                contexts=[],
            )

        best_score = contexts[0].score
        relevant_contexts = [
            context for context in contexts if context.score >= best_score * 0.45
        ]

        question_tokens = set(tokenize(question))
        candidate_sentences = []
        for result in relevant_contexts:
            for sentence in split_sentences(result.chunk.text):
                overlap = keyword_overlap(question, sentence)
                if overlap > 0:
                    sentence_tokens = set(tokenize(sentence))
                    intent_overlap = len(
                        question_tokens & sentence_tokens & ANSWER_INTENT_TERMS
                    )
                    candidate_sentences.append(
                        (
                            overlap + intent_overlap * 3,
                            overlap,
                            result.score,
                            result.chunk.chunk_id,
                            sentence,
                        )
                    )

        if candidate_sentences:
            candidate_sentences.sort(key=lambda item: (item[0], item[1], item[2]), reverse=True)
            selected = [sentence for _, _, _, _, sentence in candidate_sentences[:3]]
        else:
            selected = [result.chunk.text for result in relevant_contexts[:2]]

        citations = unique_preserve_order(result.chunk.chunk_id for result in relevant_contexts[:3])
        answer_text = " ".join(selected)
        citation_text = " ".join(f"[{citation}]" for citation in citations)

        return Answer(
            question=question,
            answer=f"{answer_text} {citation_text}".strip(),
            citations=citations,
            contexts=contexts,
        )
