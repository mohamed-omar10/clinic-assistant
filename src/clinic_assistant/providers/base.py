from typing import Protocol

class LLMProvider(Protocol):
    name: str
    def answer(self, question: str, chunks: list[dict]) -> str: ...
