"""Calculator registry shape, shared by every calculator module."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from manifestline.errors import refuse
from manifestline.validation import FULL_BP


@dataclass(frozen=True)
class Calculator:
    name: str
    description: str
    params: tuple[str, ...]
    func: Callable[..., int | list[int] | None]


def calc(
    name: str, description: str, params: str, func: Callable[..., int | list[int] | None]
) -> Calculator:
    return Calculator(name, description, tuple(params.split()), func)


def non_negative(**values: int) -> None:
    """Refuse any negative calculator input with a typed error."""
    for name, value in values.items():
        if value < 0:
            raise refuse("bad_value", f"{name} cannot be negative")


def ceil_div(numerator: int, denominator: int) -> int:
    """Ceiling division for billable quantities that round up."""
    return -(-numerator // denominator)


def share_bp(name: str, bp: int) -> None:
    """Refuse a basis-point share above 100%."""
    if bp < 0 or bp > FULL_BP:
        raise refuse("bad_value", f"{name} cannot exceed 100%")
