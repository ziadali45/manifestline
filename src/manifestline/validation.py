"""Exact numeric parsing and formatting.

Money is USD integer cents, rates are basis points, mass is grams and
length is millimetres. Fractional cents are refused, never rounded
silently. Unknown values stay ``None`` end to end; they are never
coerced to zero.
"""

from __future__ import annotations

from datetime import date
from decimal import Decimal, InvalidOperation

from manifestline.errors import refuse

FULL_BP = 10_000


def parse_cents(text: str) -> int:
    """Parse a decimal amount into integer cents, refusing fractions."""
    try:
        value = Decimal(text.strip())
    except (InvalidOperation, AttributeError) as exc:
        raise refuse("bad_value", f"not a money amount: {text!r}") from exc
    cents = value * 100
    if cents != cents.to_integral_value():
        raise refuse("bad_value", f"fractional cents refused: {text!r}")
    return int(cents)


def format_cents(cents: int | None) -> str:
    """Format integer cents as a decimal string; unknown stays unknown."""
    if cents is None:
        return "unknown"
    sign = "-" if cents < 0 else ""
    whole, frac = divmod(abs(cents), 100)
    return f"{sign}{whole}.{frac:02d}"


def parse_int(text: str, *, field: str) -> int:
    try:
        return int(text.strip(), 10)
    except (ValueError, AttributeError) as exc:
        raise refuse("bad_value", f"{field} must be a whole number: {text!r}") from exc


def parse_bp(text: str, *, field: str) -> int:
    """Parse a percentage like ``12.5`` into basis points (1250)."""
    try:
        value = Decimal(text.strip())
    except (InvalidOperation, AttributeError) as exc:
        raise refuse("bad_value", f"{field} must be a percentage: {text!r}") from exc
    bp = value * 100
    if bp != bp.to_integral_value():
        raise refuse("bad_value", f"{field} has sub-basis-point precision: {text!r}")
    return int(bp)


def format_bp(bp: int | None) -> str:
    if bp is None:
        return "unknown"
    sign = "-" if bp < 0 else ""
    whole, frac = divmod(abs(bp), 100)
    return f"{sign}{whole}.{frac:02d}%"


def parse_date(text: str, *, field: str) -> str:
    """Validate an ISO date and return its canonical form."""
    try:
        parsed = date.fromisoformat(text.strip())
    except (ValueError, AttributeError) as exc:
        raise refuse("bad_value", f"{field} must be an ISO date: {text!r}") from exc
    return parsed.isoformat()


def require_text(value: object, *, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise refuse("missing_field", f"{field} is required and must be non-blank text")
    return value.strip()


def apply_bp(amount_cents: int, bp: int) -> int:
    """Apply a basis-point rate to cents with half-up integer rounding."""
    numerator = amount_cents * bp
    if numerator >= 0:
        return (numerator + FULL_BP // 2) // FULL_BP
    return -((-numerator + FULL_BP // 2) // FULL_BP)


def ratio_bp(part: int | None, whole: int | None) -> int | None:
    """Basis-point ratio; None when either side is unknown or whole <= 0."""
    if part is None or whole is None or whole <= 0:
        return None
    return (part * FULL_BP + whole // 2) // whole


def positive(name: str, value: int) -> int:
    """Refuse non-positive calculator inputs with a typed error."""
    if value <= 0:
        raise refuse("bad_value", f"{name} must be positive")
    return value
