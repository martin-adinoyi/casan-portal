"""config.py: every deanery and parish setting lives here, nowhere else."""

# The four deaneries. Only Okene is live. 'code' is used in ID numbers.
# The codes for the other three are not decided yet, so they stay None.
DEANERIES = {
    "okene": {"name": "Okene Deanery", "code": "COD", "live": True},
    "lokoja": {"name": "Lokoja Deanery", "code": None, "live": False},
    "kabba": {"name": "Kabba Deanery", "code": None, "live": False},
    "isunlu": {"name": "Isunlu Deanery", "code": None, "live": False},
}

# Parishes of Okene Deanery.
# code  = 3-letter parish code used in the ID number
# name  = full official name
# short = everyday name, for places where the full name is too long (the card)
PARISHES = [
    {
        "code": "JNG",
        "name": "St. Joseph Catholic Church, Nagazi Uvete",
        "short": "St. Joseph, Nagazi",
    },
    {
        "code": "JEN",
        "name": "St. Joseph Catholic Church, Enyinare",
        "short": "St. Joseph, Enyinare",
    },
    {
        "code": "LOS",
        "name": "St. Leo Catholic Church, Osisi",
        "short": "St. Leo, Osisi",
    },
    {
        "code": "PIT",
        "name": "St. Philip Catholic Church, Itakpe",
        "short": "St. Philip, Itakpe",
    },
    {
        "code": "MTA",
        "name": "St. Michael The Archangel Catholic Church, Okengwe",
        "short": "St. Michael, Okengwe",
    },
    {
        "code": "AOG",
        "name": "St. Andrew Catholic Church, Ogori",
        "short": "St. Andrew, Ogori",
    },
    {
        "code": "MIH",
        "name": "St. Matthew Catholic Church, Ihima",
        "short": "St. Matthew, Ihima",
    },
    {
        "code": "PMG",
        "name": "St. Patrick Catholic Church, Magongo",
        "short": "St. Patrick, Magongo",
    },
    {
        "code": "CKC",
        "name": "Christ The King Catholic Church, Okene",
        "short": "CKC Okene",
    },
    {"code": "TAF", "name": "St. Thomas Aquinas Chaplaincy, FCE Okene", "short": "FCE"},
    {
        "code": "OLPH",
        "name": "Our Lady Of Perpetual Help Catholic Church, Obangede",
        "short": "OLPH",
    },
]


def _check_parish_codes():
    """Stop the app early if two parishes share the same code."""
    codes = [parish["code"] for parish in PARISHES]
    if len(codes) != len(set(codes)):
        raise ValueError("Two parishes share the same code. Fix it in config.py")


_check_parish_codes()
