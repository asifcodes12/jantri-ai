from datetime import date, datetime, time, timedelta
from typing import Optional

import swisseph as swe

from app.astro.dasha import VimshottariDashaCalculator
from app.astro.nakshatra import describe_nakshatra
from app.domain.constants import SIGNS
from app.domain.models import BirthInput, Chart, PlanetPosition

_PLANETS = {
    "Sun": swe.SUN, "Moon": swe.MOON, "Mars": swe.MARS, "Mercury": swe.MERCURY,
    "Jupiter": swe.JUPITER, "Venus": swe.VENUS, "Saturn": swe.SATURN, "Rahu": swe.MEAN_NODE,
}
_UNKNOWN_TIME_NOTE = "Birth time unknown: lagna and houses skipped, Moon-based reading only"


class SwissEphemerisCalculator:
    """ChartCalculator backed by Swiss Ephemeris (Lahiri sidereal, whole-sign houses)."""

    _FLAGS = swe.FLG_MOSEPH | swe.FLG_SIDEREAL

    def __init__(self, dasha: VimshottariDashaCalculator) -> None:
        swe.set_sid_mode(swe.SIDM_LAHIRI)
        self._dasha = dasha

    def calculate(self, birth: BirthInput, as_of: date) -> Chart:
        local = datetime.combine(birth.birth_date, birth.birth_time or time(12, 0))
        jd = self._julian_day(local, birth.tz)
        longitudes = self._longitudes(jd)
        lagna_sign = self._lagna_sign(jd, birth) if birth.birth_time else None

        periods = self._dasha.build(longitudes["Moon"], local)
        return Chart(
            name=birth.name,
            birth_time_known=birth.birth_time is not None,
            note=None if birth.birth_time else _UNKNOWN_TIME_NOTE,
            lagna=SIGNS[lagna_sign] if lagna_sign is not None else None,
            planets=self._positions(longitudes, lagna_sign),
            moon_nakshatra=describe_nakshatra(longitudes["Moon"]),
            current_mahadasha=self._dasha.current(periods, as_of),
            dasha_table=periods[:12],
        )

    @staticmethod
    def _julian_day(local: datetime, tz_hours: float) -> float:
        utc = local - timedelta(hours=tz_hours)
        return swe.julday(utc.year, utc.month, utc.day, utc.hour + utc.minute / 60)

    def _longitudes(self, jd: float) -> dict[str, float]:
        result = {name: swe.calc_ut(jd, body, self._FLAGS)[0][0] for name, body in _PLANETS.items()}
        result["Ketu"] = (result["Rahu"] + 180) % 360
        return result

    def _lagna_sign(self, jd: float, birth: BirthInput) -> int:
        _, ascmc = swe.houses_ex(jd, birth.lat, birth.lon, b"W", self._FLAGS)
        return int(ascmc[0] // 30)

    @staticmethod
    def _positions(longitudes: dict[str, float], lagna_sign: Optional[int]) -> dict[str, PlanetPosition]:
        out: dict[str, PlanetPosition] = {}
        for name, lon in longitudes.items():
            sign = int(lon // 30)
            house = (sign - lagna_sign) % 12 + 1 if lagna_sign is not None else None
            out[name] = PlanetPosition(sign=SIGNS[sign], degree=round(lon % 30, 2), house=house)
        return out
