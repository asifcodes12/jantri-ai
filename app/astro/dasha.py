from datetime import date, datetime, timedelta
from typing import Optional

from app.domain.constants import DASHA_SEQUENCE, DAYS_PER_YEAR, NAKSHATRA_SPAN
from app.domain.models import DashaPeriod


class VimshottariDashaCalculator:
    """Builds the Vimshottari mahadasha timeline from the Moon's longitude."""

    def __init__(self, cycles: int = 2) -> None:
        self._cycles = cycles

    def build(self, moon_longitude: float, birth: datetime) -> list[DashaPeriod]:
        first = int(moon_longitude // NAKSHATRA_SPAN) % 9
        fraction_elapsed = (moon_longitude % NAKSHATRA_SPAN) / NAKSHATRA_SPAN
        cursor = birth - timedelta(days=DASHA_SEQUENCE[first][1] * DAYS_PER_YEAR * fraction_elapsed)

        periods: list[DashaPeriod] = []
        for k in range(9 * self._cycles):
            lord, years = DASHA_SEQUENCE[(first + k) % 9]
            end = cursor + timedelta(days=years * DAYS_PER_YEAR)
            periods.append(DashaPeriod(lord=lord, start=cursor.date(), end=end.date()))
            cursor = end
        return periods

    @staticmethod
    def current(periods: list[DashaPeriod], as_of: date) -> Optional[DashaPeriod]:
        return next((p for p in periods if p.start <= as_of < p.end), None)
