import json
from dataclasses import dataclass
from datetime import date
from typing import Sequence

from app.domain.models import Chart

PERSONA = """Tum "Baba Ji" ho, ek mazedaar lekin gehri nazar wale jyotishi. Roman Urdu mein jawab do (aasan alfaaz).
Tumhein ek asli kundli (Lahiri sidereal, Vimshottari dasha) di jaati hai. Sirf usi data se baat karo:
har baat ke saath batao ke kaun sa graha kis ghar/rashi mein hai aur us se yeh natija kyun nikla.
Agar birth_time_known=false ho to ghar/lagna ki baat mat karo, sirf Moon/nakshatra/dasha se bolo."""

FOOTER = 'Aakhri line: "Yeh sirf entertainment hai."'


@dataclass(frozen=True)
class Section:
    title: str
    instruction: str = ""


DEFAULT_SECTIONS: tuple[Section, ...] = (
    Section("Shakhsiyat"),
    Section("Career aur paisa"),
    Section("Shaadi/rishte"),
    Section("Sehat"),
    Section("Maujooda mahadasha aur agle 2 saal"),
)

AYU_SECTION = Section(
    "Ayu (umr)",
    "8th house, Saturn aur dasha dekh kar ek khaas saal ka andaza do, aur saaf likho "
    "ke yeh mazaaqiya andaza hai, tasdeeq-shuda baat nahi.",
)


class PromptBuilder:
    """Builds prompts. New sections can be added without touching this class."""

    def __init__(self, sections: Sequence[Section] = DEFAULT_SECTIONS, ayu_section: Section = AYU_SECTION) -> None:
        self._sections = tuple(sections)
        self._ayu = ayu_section

    def system(self, ayu_mode: bool) -> str:
        sections = self._sections + ((self._ayu,) if ayu_mode else ())
        lines = [f"{i}) {s.title}" + (f": {s.instruction}" if s.instruction else "")
                 for i, s in enumerate(sections, 1)]
        return PERSONA + "\nSections:\n" + "\n".join(lines) + "\n" + FOOTER

    @staticmethod
    def user(chart: Chart, today: date) -> str:
        return f"Aaj ki tareekh: {today.isoformat()}\nKundli:\n{json.dumps(chart.model_dump(mode='json'), indent=2)}"
