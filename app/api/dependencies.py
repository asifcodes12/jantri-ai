from functools import lru_cache

from app.astro.dasha import VimshottariDashaCalculator
from app.astro.swiss_calculator import SwissEphemerisCalculator
from app.config import get_settings
from app.llm.factory import build_llm_client
from app.llm.prompts import PromptBuilder
from app.services.reading_service import ReadingService
from app.storage.memory import InMemoryReadingRepository


@lru_cache
def get_service() -> ReadingService:
    """Composition root: the only place concrete classes are wired together."""
    return ReadingService(
        calculator=SwissEphemerisCalculator(VimshottariDashaCalculator()),
        llm=build_llm_client(get_settings()),
        prompts=PromptBuilder(),
        repository=InMemoryReadingRepository(),
    )
