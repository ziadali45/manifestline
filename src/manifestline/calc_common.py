"""Calculator registry shape, shared by every calculator module."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass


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
