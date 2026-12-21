from app.domain.errors import LLMError


class UnconfiguredLLMClient:
    """Null object: keeps the app bootable (and /chart usable) without an API key."""

    def complete(self, system: str, user: str) -> str:
        raise LLMError("LLM set nahi hai. .env mein LLM_BASE_URL, LLM_API_KEY aur LLM_MODEL daalo.")
