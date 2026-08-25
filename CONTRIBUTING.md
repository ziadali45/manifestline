# Contributing

## Setup

```bash
pip install -e ".[dev]" --all-groups
```

## Quality gate

```bash
make gate
```

Runs ruff (lint + format check), mypy strict, the duplication
checker, pip-audit, and pytest with coverage. The coverage floor in
the Makefile and CI only ratchets up as tests land.

## Rules

- One home per piece of knowledge: declare entities once in the
  catalogue modules; derive store, CLI, contracts and docs from them.
- No filler: every module is wired into real services or the CLI and
  covered by outcome tests. Calculators must be reachable via
  `calc run` (guard test).
- Typed errors with stable codes; never silently clamp, zero,
  truncate or skip. Unknown stays `None`.
- Bound SQL parameters only; identifiers only from declarations;
  aggregation in SQL, not Python loops over whole tables.
- One transaction boundary per multi-row write; audit every mutation.
- Tests assert outcomes (values, JSON, exit codes), not shape.
- Modules target at most ~300 lines; nothing over 500.
- Commit messages use conventional prefixes and describe the product
  change only.
