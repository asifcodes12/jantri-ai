from app.config import Settings
from app.llm.interfaces import LLMClient
from app.llm.openai_compatible import OpenAICompatibleClient
from app.llm.unconfigured import UnconfiguredLLMClient


def build_llm_client(settings: Settings) -> LLMClient:
    if settings.llm_base_url and settings.llm_model:
        return OpenAICompatibleClient(
            base_url=settings.llm_base_url,
            api_key=settings.llm_api_key,
            model=settings.llm_model,
            timeout=settings.llm_timeout_seconds,
        )
    return UnconfiguredLLMClient()
