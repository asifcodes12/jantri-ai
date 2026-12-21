from app.domain.constants import NAKSHATRA_SPAN, NAKSHATRAS, PADA_SPAN


def describe_nakshatra(longitude: float) -> str:
    index = int(longitude // NAKSHATRA_SPAN)
    pada = int((longitude % NAKSHATRA_SPAN) // PADA_SPAN) + 1
    return f"{NAKSHATRAS[index]} (pada {pada})"
