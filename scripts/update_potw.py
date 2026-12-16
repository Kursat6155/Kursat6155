#!/usr/bin/env python3
"""Update the Problem of the Week block in README.md.

The problem data is downloaded from Kursat6155/problem-of-the-week (override
with the POTW_SOURCE_URL environment variable) and falls back to the local
copy at data/problems.json if the download fails. The problem is chosen using
the current ISO week number: index = (week - 1) % number_of_problems. The
rendered Markdown block is inserted between the <!-- POTW:START --> and
<!-- POTW:END --> markers in README.md. The script is idempotent and uses only
the Python standard library.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS_FILE = ROOT / "data" / "problems.json"
DEFAULT_SOURCE_URL = (
    "https://raw.githubusercontent.com/Kursat6155/problem-of-the-week/"
    "main/src/potw/data/problems.json"
)
SOURCE_URL = os.environ.get("POTW_SOURCE_URL") or DEFAULT_SOURCE_URL
FETCH_TIMEOUT = 20
README_FILE = ROOT / "README.md"
START_MARKER = "<!-- POTW:START -->"
END_MARKER = "<!-- POTW:END -->"

PILLARS = {
    "energy": ("⚡", "Energy"),
    "ai": ("🤖", "AI"),
    "math": ("📐", "Mathematics"),
}


def validate_problems(problems: Any, source: str) -> list[dict[str, Any]]:
    if not isinstance(problems, list) or not problems:
        raise ValueError(f"{source} must contain a non-empty JSON array")
    for problem in problems:
        missing = {"id", "pillar", "title", "problem", "hint", "answer"} - set(problem)
        if missing:
            raise ValueError(
                f"Problem {problem.get('id', '?')} is missing fields: {sorted(missing)}"
            )
        if problem["pillar"] not in PILLARS:
            raise ValueError(f"Problem {problem['id']} has unknown pillar {problem['pillar']!r}")
    return sorted(problems, key=lambda p: int(p["id"]))


def load_problems(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as fh:
        problems = json.load(fh)
    return validate_problems(problems, str(path))


def fetch_problems(url: str) -> list[dict[str, Any]]:
    with urllib.request.urlopen(url, timeout=FETCH_TIMEOUT) as response:
        raw = response.read()
    problems = json.loads(raw.decode("utf-8"))
    return validate_problems(problems, url)


def load_source_problems(url: str, fallback_path: Path) -> list[dict[str, Any]]:
    try:
        return fetch_problems(url)
    except Exception as exc:
        print(
            f"warning: failed to download problems from {url} ({exc}); "
            f"falling back to {fallback_path}",
            file=sys.stderr,
        )
        return load_problems(fallback_path)


def pick_problem(problems: list[dict[str, Any]], week: int) -> dict[str, Any]:
    return problems[(week - 1) % len(problems)]


def render_block(problem: dict[str, Any]) -> str:
    emoji, label = PILLARS[problem["pillar"]]
    lines = [
        f"### {problem['title']}",
        "",
        f"{emoji} **{label}** · Problem #{int(problem['id']):02d}",
        "",
        problem["problem"].strip(),
        "",
        "<details>",
        f"<summary>{emoji} Hint &amp; answer</summary>",
        "",
        f"**Hint:** {problem['hint'].strip()}",
        "",
        f"**Answer:** {problem['answer'].strip()}",
        "",
        "</details>",
    ]
    return "\n".join(lines)


def replace_block(readme: str, block: str) -> str:
    start = readme.find(START_MARKER)
    end = readme.find(END_MARKER)
    if start == -1 or end == -1:
        raise ValueError("README.md must contain both POTW markers")
    if end < start:
        raise ValueError("POTW:END marker appears before POTW:START marker")
    before = readme[: start + len(START_MARKER)]
    after = readme[end:]
    return f"{before}\n{block}\n{after}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--week",
        type=int,
        default=None,
        help="ISO week number (1-53); defaults to the current ISO week",
    )
    parser.add_argument(
        "--readme",
        type=Path,
        default=README_FILE,
        help="Path to README.md (defaults to the repository README)",
    )
    parser.add_argument(
        "--problems",
        type=Path,
        default=None,
        help=(
            "Load problems from this local JSON file instead of downloading "
            "the remote source"
        ),
    )
    args = parser.parse_args(argv)

    if args.week is None:
        week = dt.date.today().isocalendar().week
    else:
        if not 1 <= args.week <= 53:
            parser.error("--week must be between 1 and 53")
        week = args.week

    if args.problems is not None:
        problems = load_problems(args.problems)
    else:
        problems = load_source_problems(SOURCE_URL, PROBLEMS_FILE)
    problem = pick_problem(problems, week)
    block = render_block(problem)

    readme_path: Path = args.readme
    if not readme_path.exists():
        raise FileNotFoundError(f"README not found: {readme_path}")
    current = readme_path.read_text(encoding="utf-8")
    updated = replace_block(current, block)

    if updated == current:
        print(
            f"README.md already up to date for ISO week {week} "
            f"(problem #{problem['id']}, {problem['pillar']})."
        )
        return 0

    readme_path.write_text(updated, encoding="utf-8")
    print(
        f"Updated README.md for ISO week {week} "
        f"(problem #{problem['id']}, {problem['pillar']}: {problem['title']})."
    )
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
