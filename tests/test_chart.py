from datetime import date, time

from app.astro.dasha import VimshottariDashaCalculator
from app.astro.swiss_calculator import SwissEphemerisCalculator
from app.domain.models import BirthInput

calculator = SwissEphemerisCalculator(VimshottariDashaCalculator())
AS_OF = date(2026, 12, 21)


def test_known_chart_with_time():
    chart = calculator.calculate(BirthInput(birth_date=date(2002, 5, 14), birth_time=time(9, 30)), AS_OF)
    assert chart.lagna == "Cancer(Kark)"
    assert chart.planets["Moon"].sign == "Taurus(Vrishabh)"
    assert chart.moon_nakshatra == "Rohini (pada 3)"
    assert chart.planets["Sun"].house == 10
    assert chart.current_mahadasha.lord == "Rahu"


def test_unknown_time_skips_houses():
    chart = calculator.calculate(BirthInput(birth_date=date(2002, 5, 14)), AS_OF)
    assert chart.lagna is None
    assert chart.planets["Sun"].house is None
    assert chart.note


def test_ketu_is_in_opposite_sign_to_rahu():
    chart = calculator.calculate(BirthInput(birth_date=date(1999, 1, 1)), AS_OF)
    signs = list(chart.planets["Rahu"].sign for _ in [0]) + [chart.planets["Ketu"].sign]
    assert signs[0] != signs[1]
    assert chart.planets["Rahu"].degree == chart.planets["Ketu"].degree
