from datetime import date

from app.astro.dasha import VimshottariDashaCalculator
from app.astro.swiss_calculator import SwissEphemerisCalculator
from app.domain.models import BirthInput, ReadingRequest
from app.llm.prompts import PromptBuilder
from app.services.reading_service import ReadingService
from app.storage.memory import InMemoryReadingRepository


class FakeLLM:
    def __init__(self):
        self.calls = []

    def complete(self, system: str, user: str) -> str:
        self.calls.append((system, user))
        return "fake reading"


def make_service(llm):
    return ReadingService(
        calculator=SwissEphemerisCalculator(VimshottariDashaCalculator()),
        llm=llm, prompts=PromptBuilder(), repository=InMemoryReadingRepository(),
        today=lambda: date(2026, 12, 21),
    )


def test_read_returns_llm_text_and_saves():
    llm = FakeLLM()
    service = make_service(llm)
    reading = service.read(ReadingRequest(birth=BirthInput(birth_date=date(2002, 5, 14))))
    assert reading.text == "fake reading"
    assert "Ayu" not in llm.calls[0][0]


def test_ayu_section_only_when_enabled():
    llm = FakeLLM()
    make_service(llm).read(ReadingRequest(birth=BirthInput(birth_date=date(2002, 5, 14)), ayu_mode=True))
    assert "Ayu (umr)" in llm.calls[0][0]
