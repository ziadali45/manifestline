"""Typed domain errors with stable machine-readable codes.

Every refusal in Manifestline is a :class:`DomainError` carrying a stable
``code`` so CLI callers can branch on the code rather than message text.
Exit-code mapping lives in the CLI layer: answered=0, negative/partial=1,
unusable input or environment=2.
"""

from __future__ import annotations


class DomainError(Exception):
    """A typed refusal. ``code`` is stable; ``message`` is human context."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message

    def __repr__(self) -> str:
        return f"DomainError({self.code!r}, {self.message!r})"


CODES = frozenset(
    {
        "actor_required",
        "already_exists",
        "bad_value",
        "database_error",
        "forbidden",
        "internal_error",
        "invalid_transition",
        "missing_field",
        "not_found",
        "overpayment",
        "readonly_field",
        "schema_too_new",
        "schema_violation",
        "secret_unavailable",
        "staff_bootstrap",
        "state_conflict",
        "too_large",
        "unique_violation",
        "unknown_entity",
        "unknown_field",
        "unknown_reference",
    }
)


def refuse(code: str, message: str) -> DomainError:
    """Build a DomainError, guarding against unregistered codes."""
    if code not in CODES:
        raise AssertionError(f"unregistered error code: {code}")
    return DomainError(code, message)
