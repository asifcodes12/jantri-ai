from datetime import date
from typing import Protocol

from app.domain.models import BirthInput, Chart


class ChartCalculator(Protocol):
    """Anything that can turn birth details into a Chart."""

    def calculate(self, birth: BirthInput, as_of: date) -> Chart: ...
