"""Static astrology reference data. No logic lives here."""

SIGNS = [
    "Aries(Mesh)", "Taurus(Vrishabh)", "Gemini(Mithun)", "Cancer(Kark)",
    "Leo(Simha)", "Virgo(Kanya)", "Libra(Tula)", "Scorpio(Vrishchik)",
    "Sagittarius(Dhanu)", "Capricorn(Makar)", "Aquarius(Kumbh)", "Pisces(Meen)",
]

NAKSHATRAS = [
    "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra", "Punarvasu",
    "Pushya", "Ashlesha", "Magha", "Purva Phalguni", "Uttara Phalguni", "Hasta",
    "Chitra", "Swati", "Vishakha", "Anuradha", "Jyeshtha", "Mula", "Purva Ashadha",
    "Uttara Ashadha", "Shravana", "Dhanishta", "Shatabhisha", "Purva Bhadrapada",
    "Uttara Bhadrapada", "Revati",
]

NAKSHATRA_SPAN = 360 / 27
PADA_SPAN = NAKSHATRA_SPAN / 4
DAYS_PER_YEAR = 365.25

# (lord, years) in Vimshottari order
DASHA_SEQUENCE = [
    ("Ketu", 7), ("Venus", 20), ("Sun", 6), ("Moon", 10), ("Mars", 7),
    ("Rahu", 18), ("Jupiter", 16), ("Saturn", 19), ("Mercury", 17),
]
