"""Duplication gate: exact duplicate lines and repeated 6-line blocks.

Filtered basis excludes blank/comment lines, import lines and
punctuation-only lines (closing brackets and the like).
Ceilings ratchet down only; a red gate is reported red.
"""

from __future__ import annotations

import argparse
import collections
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCAN = [ROOT / "src", ROOT / "tests"]


def collect() -> list[tuple[pathlib.Path, list[str]]]:
    files: list[tuple[pathlib.Path, list[str]]] = []
    for base in SCAN:
        for path in sorted(base.rglob("*.py")):
            lines = []
            for raw in path.read_text(encoding="utf-8").splitlines():
                stripped = raw.strip()
                if not stripped or stripped.startswith("#"):
                    continue
                if stripped.startswith(("import ", "from ")):
                    continue
                if all(char in "()[]{},:" for char in stripped):
                    continue
                lines.append(stripped)
            files.append((path, lines))
    return files


def measure() -> dict[str, float | int]:
    files = collect()
    total = sum(len(lines) for _, lines in files)
    counts: collections.Counter[str] = collections.Counter()
    for _, lines in files:
        counts.update(lines)
    extra = sum(count - 1 for count in counts.values() if count > 1)
    blocks: collections.Counter[tuple[str, ...]] = collections.Counter()
    for _, lines in files:
        for index in range(len(lines) - 5):
            blocks[tuple(lines[index : index + 6])] += 1
    repeated_blocks = sum(1 for count in blocks.values() if count > 1)
    return {
        "total": total,
        "extra": extra,
        "filtered_pct": round(100.0 * extra / total, 2) if total else 0.0,
        "blocks": repeated_blocks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-filtered", type=float, default=24.5)
    parser.add_argument("--max-blocks", type=int, default=24)
    args = parser.parse_args(argv)
    result = measure()
    print(
        f"duplication filtered {result['filtered_pct']}% "
        f"extra {result['extra']}/{result['total']} blocks {result['blocks']} "
        f"ceilings {args.max_filtered}%/{args.max_blocks}"
    )
    ok = (
        float(result["filtered_pct"]) <= args.max_filtered
        and int(result["blocks"]) <= args.max_blocks
    )
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
