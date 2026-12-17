"""Bangladeshi mobile number utilities."""
from __future__ import annotations

import re
from dataclasses import dataclass

OPERATORS = {
    "013": "Grameenphone",
    "017": "Grameenphone",
    "014": "Banglalink",
    "019": "Banglalink",
    "015": "Teletalk",
    "016": "Robi (Airtel)",
    "018": "Robi",
}

_MOBILE = re.compile(r"^01[3-9]\d{8}$")


@dataclass(frozen=True)
class BDPhone:
    national: str  # 01XXXXXXXXX

    @property
    def e164(self) -> str:
        return "+88" + self.national

    @property
    def operator(self) -> str:
        return OPERATORS.get(self.national[:3], "Unknown")

    @property
    def masked(self) -> str:
        return self.national[:5] + "****" + self.national[-2:]

    def __str__(self) -> str:
        return self.e164


def parse(value: str | int | None) -> BDPhone | None:
    """Return a BDPhone for any common input format, or None if it is not a valid BD mobile number.

    Accepts: 01712345678, 1712345678, 8801712345678, +880 1712-345678, 00880..., (+88) 017...
    """
    if value is None:
        return None
    digits = re.sub(r"\D", "", str(value))
    if digits.startswith("00"):
        digits = digits[2:]
    if digits.startswith("880"):
        digits = digits[2:]          # 8801XXXXXXXXX -> 01XXXXXXXXX
    elif digits.startswith("88") and len(digits) == 13:
        digits = digits[2:]
    if len(digits) == 10 and digits.startswith("1"):
        digits = "0" + digits
    return BDPhone(digits) if _MOBILE.match(digits) else None


def is_valid(value) -> bool:
    return parse(value) is not None


def normalize(value, fmt: str = "e164") -> str | None:
    """fmt: 'e164' (+8801…), 'national' (01…), 'international' (8801…)."""
    p = parse(value)
    if not p:
        return None
    return {"e164": p.e164, "national": p.national, "international": p.e164[1:]}[fmt]


def extract_all(text: str) -> list[BDPhone]:
    """Find every BD mobile number inside free text (SMS, chat logs, form notes)."""
    found, seen = [], set()
    for m in re.finditer(r"(?:\+?88)?[\s-]?0?1[3-9](?:[\s-]?\d){8}", text):
        p = parse(m.group())
        if p and p.national not in seen:
            seen.add(p.national)
            found.append(p)
    return found
