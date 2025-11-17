"""Question evaluation pipeline.

This module ties an LLM scoring call to the application's CRUD layer.
"""
from .llm_agent import score_answer_with_llm


def evaluate_question_answer(question: str, answer: str) -> dict:
    """Use the LLM agent to evaluate an answer. Returns dict with score and feedback.

    score is normalized to 0-100 integer and feedback is a string.
    """
    res = score_answer_with_llm(question, answer)
    # ensure shape
    score = int(res.get("score", 50)) if res else 50
    feedback = res.get("feedback", "") if res else ""
    return {"score": score, "feedback": feedback}
