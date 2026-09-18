COVERAGE_FLOOR ?= 90
UV ?= uv

.PHONY: gate lint type duplication audit test coverage

gate: lint type duplication audit test

lint:
	$(UV) run ruff check src tests tools
	$(UV) run ruff format --check src tests tools

type:
	$(UV) run mypy

duplication:
	python3 tools/duplication.py --max-filtered 24.0 --max-blocks 20

audit:
	$(UV) run pip-audit

test:
	$(UV) run pytest --cov=manifestline --cov-fail-under=$(COVERAGE_FLOOR) -q

coverage:
	$(UV) run pytest --cov=manifestline --cov-report=term-missing -q
