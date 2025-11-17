"""LLM integration helper. Uses `openai` package if available and configured.

If `openai` is not installed or no API key is set, methods fall back to
deterministic placeholders so the app can run without API credentials.
"""
import os
from typing import Optional

try:
    import openai
except Exception:
    openai = None


class LLMClient:
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-3.5-turbo"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        if openai and self.api_key:
            openai.api_key = self.api_key

    def generate(self, prompt: str, max_tokens: int = 256) -> str:
        """Generate text using configured LLM provider or return a placeholder.

        Returns a string result.
        """
        if openai and self.api_key:
            try:
                # use chat completion api when available
                if "gpt-" in self.model:
                    resp = openai.ChatCompletion.create(
                        model=self.model,
                        messages=[{"role": "user", "content": prompt}],
                        max_tokens=max_tokens,
                    )
                    return resp.choices[0].message.content.strip()
                else:
                    resp = openai.Completion.create(
                        model=self.model, prompt=prompt, max_tokens=max_tokens
                    )
                    return resp.choices[0].text.strip()
            except Exception as e:
                return f"[llm error: {e}]"

        # Fallback deterministic placeholder
        return f"[llm-placeholder] {prompt[:200]}"


def score_answer_with_llm(question: str, answer: str) -> dict:
    client = LLMClient()
    prompt = (
        "You are an expert grader. Given the QUESTION and STUDENT ANSWER, respond with a JSON"
        " object containing 'score' (0-100 integer) and 'feedback' (string).\n\nQUESTION:\n"
        + question
        + "\n\nSTUDENT ANSWER:\n"
        + answer
    )
    resp = client.generate(prompt, max_tokens=256)
    # If the model returns JSON-like text we try to extract score and feedback.
    # Fallback: return a simple neutral score.
    import json

    try:
        obj = json.loads(resp)
        return {"score": int(obj.get("score", 50)), "feedback": obj.get("feedback", "")}
    except Exception:
        return {"score": 50, "feedback": resp}
