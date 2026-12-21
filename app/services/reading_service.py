from datetime import date
from typing import Callable

from app.astro.interfaces import ChartCalculator
from app.domain.models import BirthInput, Chart, Reading, ReadingRequest
from app.llm.interfaces import LLMClient
from app.llm.prompts import PromptBuilder
from app.storage.interfaces import ReadingRepository


class ReadingService:
    """Orchestrates chart -> prompt -> LLM -> storage. Depends only on abstractions."""

    def __init__(self, calculator: ChartCalculator, llm: LLMClient, prompts: PromptBuilder,
                 repository: ReadingRepository, today: Callable[[], date] = date.today) -> None:
        self._calculator = calculator
        self._llm = llm
        self._prompts = prompts
        self._repository = repository
        self._today = today

    def chart(self, birth: BirthInput) -> Chart:
        return self._calculator.calculate(birth, self._today())

    def read(self, request: ReadingRequest) -> Reading:
        today = self._today()
        chart = self._calculator.calculate(request.birth, today)
        text = self._llm.complete(
            system=self._prompts.system(request.ayu_mode),
            user=self._prompts.user(chart, today),
        )
        reading = Reading(chart=chart, text=text)
        self._repository.save(reading)
        return reading
