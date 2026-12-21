from typing import Protocol


class LLMClient(Protocol):
    """Anything that turns a system + user prompt into text. Raises LLMError on failure."""

    def complete(self, system: str, user: str) -> str: ...
