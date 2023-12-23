"""Repository guards: hygiene, module size, SQL discipline, registries."""

import pathlib
import re
import subprocess

from manifestline import catalog, checks, reports

ROOT = pathlib.Path(__file__).resolve().parent.parent
FORBIDDEN_TRACKED = {
    "STATE.md",
    "TODO.md",
    "PLAN.md",
    "NOTES.md",
    "SCRATCH.md",
    ".env",
}


def _tracked() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=False
    )
    return result.stdout.splitlines()


def test_no_internal_notes_or_secrets_tracked() -> None:
    tracked = _tracked()
    if not tracked:
        return  # pre-first-commit tree; guard activates once tracked
    names = {pathlib.Path(item).name for item in tracked}
    assert not (names & FORBIDDEN_TRACKED)
    assert not any(item.endswith((".db", ".log", ".coverage")) for item in tracked)
    assert ".env.example" in tracked


def test_gitignore_covers_required_patterns() -> None:
    text = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for pattern in (
        ".env",
        "*.log",
        "__pycache__/",
        ".pytest_cache/",
        ".flake8_cache/",
        ".mypy_cache/",
        ".coverage",
        "htmlcov/",
        "dist/",
        "build/",
        "*.egg-info/",
        ".venv/",
        "node_modules/",
        ".DS_Store",
        "STATE.md",
        "TODO.md",
    ):
        assert pattern in text, pattern
    assert "!.env.example" in text


def test_no_module_over_500_lines() -> None:
    for path in (ROOT / "src/manifestline").glob("*.py"):
        lines = len(path.read_text(encoding="utf-8").splitlines())
        assert lines <= 500, f"{path.name} has {lines} lines"


def test_no_function_local_imports_or_debug() -> None:
    for path in (ROOT / "src/manifestline").glob("*.py"):
        text = path.read_text(encoding="utf-8")
        assert "print(" not in text or path.name == "cli.py", path.name
        assert "TODO" not in text and "FIXME" not in text, path.name
        for line in text.splitlines():
            stripped = line.strip()
            if line.startswith("    ") and re.match(
                r"(import [a-z_]|from [a-z_.]+ import )", stripped
            ):
                raise AssertionError(f"function-local import in {path.name}: {line}")


def test_no_mid_file_imports() -> None:
    for path in (ROOT / "src/manifestline").glob("*.py"):
        seen_code = False
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith(("def ", "class ", "@")):
                seen_code = True
            if seen_code and line.startswith(("import ", "from ")):
                raise AssertionError(f"mid-file import in {path.name}: {line}")


def test_sql_only_in_store() -> None:
    pattern = re.compile(r"\b(SELECT|INSERT INTO|UPDATE \w+ SET|DELETE FROM)\b")
    for path in (ROOT / "src/manifestline").glob("*.py"):
        if path.name in {"store.py", "store_aggregates.py", "backup.py"}:
            continue
        assert not pattern.search(path.read_text(encoding="utf-8")), path.name


def test_registries_cover_catalogue() -> None:
    for area in catalog.AREAS:
        assert f"area-{area}" in reports.REGISTRY
    assert len(checks.REGISTRY) >= 20
    assert len(reports.REGISTRY) >= 20


def test_error_codes_registered() -> None:
    from manifestline.errors import CODES

    used: set[str] = set()
    for path in (ROOT / "src/manifestline").glob("*.py"):
        used.update(re.findall(r'refuse\("([a-z_]+)"', path.read_text()))
    assert used <= CODES, used - CODES


def test_env_vars_documented() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name in (
        "MANIFESTLINE_DB",
        "MANIFESTLINE_LOG_LEVEL",
        "MANIFESTLINE_SENTRY_DSN",
        "MANIFESTLINE_VAT_BP",
        "MANIFESTLINE_DETENTION_FREE_DAYS",
    ):
        assert name in readme
        assert name in (ROOT / ".env.example").read_text(encoding="utf-8")
