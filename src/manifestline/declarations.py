"""Entity declarations: the single home for catalogue shape knowledge.

Each freight-forwarding record type is declared once here (via the
catalogue modules) with its fields, workflow states and transitions.
The store, engine, CLI, import contracts and documentation all derive
their behaviour from these declarations, so a field exists in exactly
one place.
"""

from __future__ import annotations

import itertools
import re
from dataclasses import dataclass
from dataclasses import field as dc_field

from manifestline.errors import refuse

FIELD_KINDS = frozenset(
    {"text", "cents", "count", "bp", "grams", "mm", "date", "bool", "ref", "enum"}
)
INTEGER_KINDS = frozenset({"cents", "count", "bp", "grams", "mm", "bool"})
_NAME = re.compile(r"^[a-z][a-z0-9_]*$")


@dataclass(frozen=True)
class Field:
    """One declared field on an entity."""

    name: str
    kind: str
    required: bool = False
    readonly: bool = False
    ref: str | None = None
    choices: tuple[str, ...] = ()
    minimum: int | None = None

    def __post_init__(self) -> None:
        if not _NAME.match(self.name):
            raise ValueError(f"bad field name: {self.name!r}")
        if self.kind not in FIELD_KINDS:
            raise ValueError(f"bad field kind: {self.kind!r}")
        if self.kind == "ref" and not self.ref:
            raise ValueError(f"ref field {self.name} needs a target entity")
        if self.kind == "enum" and not self.choices:
            raise ValueError(f"enum field {self.name} needs choices")


def text(name: str, *, required: bool = False, readonly: bool = False) -> Field:
    return Field(name, "text", required=required, readonly=readonly)


def cents(name: str, *, required: bool = False, readonly: bool = False) -> Field:
    return Field(name, "cents", required=required, readonly=readonly)


def count(name: str, *, required: bool = False, minimum: int | None = 0) -> Field:
    return Field(name, "count", required=required, minimum=minimum)


def bp(name: str, *, required: bool = False) -> Field:
    return Field(name, "bp", required=required, minimum=0)


def grams(name: str, *, required: bool = False) -> Field:
    return Field(name, "grams", required=required, minimum=0)


def mm(name: str, *, required: bool = False) -> Field:
    return Field(name, "mm", required=required, minimum=0)


def day(name: str, *, required: bool = False) -> Field:
    return Field(name, "date", required=required)


def flag(name: str) -> Field:
    return Field(name, "bool")


def ref(name: str, target: str, *, required: bool = False) -> Field:
    return Field(name, "ref", required=required, ref=target)


def enum(name: str, choices: tuple[str, ...], *, required: bool = False) -> Field:
    return Field(name, "enum", required=required, choices=choices)


@dataclass(frozen=True)
class Entity:
    """One declared record type with a small workflow."""

    name: str
    area: str
    fields: tuple[Field, ...]
    states: tuple[str, ...] = ("open", "closed")
    transitions: tuple[tuple[str, str], ...] = (("open", "closed"),)
    unique: tuple[str, ...] = ()
    diary_date: str | None = None
    money_field: str | None = None
    _by_name: dict[str, Field] = dc_field(default_factory=dict, init=False, repr=False)

    def __post_init__(self) -> None:
        if not _NAME.match(self.name):
            raise ValueError(f"bad entity name: {self.name!r}")
        seen: dict[str, Field] = {}
        for item in self.fields:
            if item.name in seen or item.name in {"id", "state", "created_at", "updated_at"}:
                raise ValueError(f"duplicate/reserved field {item.name} on {self.name}")
            seen[item.name] = item
        object.__setattr__(self, "_by_name", seen)
        for source, target in self.transitions:
            if source not in self.states or target not in self.states:
                raise ValueError(f"transition outside states on {self.name}")
        for name in self.unique:
            if name not in seen:
                raise ValueError(f"unique field {name} not declared on {self.name}")

    @property
    def initial_state(self) -> str:
        return self.states[0]

    @property
    def terminal_states(self) -> frozenset[str]:
        sources = {source for source, _ in self.transitions}
        return frozenset(state for state in self.states if state not in sources)

    def field(self, name: str) -> Field:
        try:
            return self._by_name[name]
        except KeyError:
            raise refuse("unknown_field", f"{self.name} has no field {name!r}") from None

    def has_field(self, name: str) -> bool:
        return name in self._by_name

    def next_states(self, state: str) -> tuple[str, ...]:
        return tuple(target for source, target in self.transitions if source == state)

    def can_transition(self, source: str, target: str) -> bool:
        return (source, target) in self.transitions


def flow(*states: str) -> tuple[tuple[str, ...], tuple[tuple[str, str], ...]]:
    """Linear workflow helper: states plus consecutive transitions."""
    return states, tuple(itertools.pairwise(states))


def _parse_field_spec(spec: str) -> Field:
    """Parse ``name:kind[:r]``, ``name:ref:target[:r]``, ``name:enum:a|b[:r]``."""
    parts = spec.split(":")
    name, kind = parts[0], parts[1]
    required = parts[-1] == "r"
    if kind == "ref":
        return ref(name, parts[2], required=required)
    if kind == "enum":
        return enum(name, tuple(parts[2].split("|")), required=required)
    if kind == "text":
        return text(name, required=required)
    if kind == "cents":
        return cents(name, required=required)
    if kind == "count":
        return count(name, required=required)
    if kind == "bp":
        return bp(name, required=required)
    if kind == "grams":
        return grams(name, required=required)
    if kind == "mm":
        return mm(name, required=required)
    if kind == "date":
        return day(name, required=required)
    if kind == "bool":
        return flag(name)
    raise ValueError(f"bad field kind in spec: {spec!r}")


def declare(
    *args: str,
    transitions: str | tuple[tuple[str, str], ...] | None = None,
    area: str = "",
) -> Entity:
    """Compact catalogue declaration; unique/diary/money derive from fields.

    Called as ``declare(name, states, fields)``; the catalogue registry
    stamps the area from the declaring module, so area knowledge lives
    in exactly one place. Transitions accept a spec string of
    space-separated ``source>target`` pairs, a tuple of pairs, or
    ``None`` for the linear state order.
    """
    if len(args) == 4:  # legacy declare(area, name, states, fields)
        area, name, states, fields = args
    elif len(args) == 3:
        name, states, fields = args
    else:
        raise ValueError(f"declare takes name, states and fields, got {len(args)} arguments")
    specs = fields.split()
    parsed = tuple(_parse_field_spec(spec) for spec in specs)
    state_tuple = tuple(states.split(","))
    money = next((item.name for item in parsed if item.kind == "cents"), None)
    diary = next((item.name for item in parsed if item.kind == "date"), None)
    unique = tuple(
        item.name for item in parsed if item.name in {"code", "reference", "number", "email"}
    )
    if isinstance(transitions, str):
        pairs = tuple(
            (source, target)
            for source, sep, target in (part.partition(">") for part in transitions.split())
            if sep
        )
        if len(pairs) != len(transitions.split()):
            raise ValueError(f"bad transition spec for {name}: {transitions!r}")
    else:
        pairs = transitions or tuple(itertools.pairwise(state_tuple))
    return Entity(
        name=name,
        area=area,
        fields=parsed,
        states=state_tuple,
        transitions=pairs,
        unique=unique,
        diary_date=diary,
        money_field=money,
    )
