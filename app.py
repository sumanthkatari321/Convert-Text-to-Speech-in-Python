"""First AI Application.

A tiny command-line assistant that can answer questions using either:
1) OpenAI (when OPENAI_API_KEY is configured), or
2) A local fallback responder (no external API required).
"""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass
class AIResponse:
    text: str
    provider: str


class FirstAIApplication:
    def __init__(self) -> None:
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.api_key = os.getenv("OPENAI_API_KEY")

    def ask(self, prompt: str) -> AIResponse:
        prompt = prompt.strip()
        if not prompt:
            return AIResponse("Please enter a non-empty question.", "local")

        if self.api_key:
            try:
                return self._ask_openai(prompt)
            except Exception:
                # Graceful fallback in case dependency/network/model issues occur.
                return self._ask_local(prompt)

        return self._ask_local(prompt)

    def _ask_openai(self, prompt: str) -> AIResponse:
        from openai import OpenAI

        client = OpenAI(api_key=self.api_key)
        response = client.responses.create(
            model=self.model,
            input=[
                {
                    "role": "system",
                    "content": "You are a concise and friendly assistant.",
                },
                {"role": "user", "content": prompt},
            ],
        )

        text = response.output_text.strip() if response.output_text else "No response generated."
        return AIResponse(text=text, provider=f"openai:{self.model}")

    def _ask_local(self, prompt: str) -> AIResponse:
        text = prompt.lower()

        if "hello" in text or "hi" in text:
            answer = "Hi! I'm your first AI app. Ask me anything."
        elif "name" in text:
            answer = "I'm First AI Application, your starter assistant."
        elif "python" in text:
            answer = "Python is a great choice for AI apps because of its ecosystem and simplicity."
        else:
            answer = (
                "I can answer basic questions locally. To unlock model-powered replies, "
                "set OPENAI_API_KEY in your environment."
            )

        return AIResponse(text=answer, provider="local")


def main() -> None:
    app = FirstAIApplication()
    print("First AI Application (type 'exit' to quit)")

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        result = app.ask(user_input)
        print(f"AI ({result.provider}): {result.text}")


if __name__ == "__main__":
    main()
