from datetime import date, time
from typing import Optional

from pydantic import BaseModel, Field


class BirthInput(BaseModel):
    name: str = Field("User", max_length=60)
    birth_date: date
    birth_time: Optional[time] = None  # None = unknown
    lat: float = Field(31.5204, ge=-90, le=90)    # Lahore default
    lon: float = Field(74.3587, ge=-180, le=180)
    tz: float = Field(5.0, ge=-12, le=14)          # Pakistan = UTC+5


class PlanetPosition(BaseModel):
    sign: str
    degree: float
    house: Optional[int] = None


class DashaPeriod(BaseModel):
    lord: str
    start: date
    end: date


class Chart(BaseModel):
    name: str
    birth_time_known: bool
    note: Optional[str] = None
    lagna: Optional[str] = None
    planets: dict[str, PlanetPosition]
    moon_nakshatra: str
    current_mahadasha: Optional[DashaPeriod] = None
    dasha_table: list[DashaPeriod]


class ReadingRequest(BaseModel):
    birth: BirthInput
    ayu_mode: bool = False


class Reading(BaseModel):
    chart: Chart
    text: str
