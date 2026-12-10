"""Check task onboarding and validate a translation JSONL without model dependencies."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("id", "source", "reference", "direct", "pivot_en", "pivot")
TASK_ROW = re.compile(
    r"^\| (\d{2}) \([A-E]\) \| \[[^\]]+\]\((docs/tasks/[^)]+)\) \|",
    re.MULTILINE,
)


def validate_translations(path):
    seen = set()
    with path.open(encoding="utf-8") as stream:
        for number, line in enumerate(stream, 1):
            prefix = f"{path}:{number}"
            try:
                row = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(f"{prefix}: invalid JSON: {error.msg}") from error
            if not isinstance(row, dict):
                raise ValueError(f"{prefix}: expected a JSON object")
            for field in FIELDS:
                if not isinstance(row.get(field), str):
                    raise ValueError(f"{prefix}: {field} must be a string")
            for field in ("id", "source", "reference"):
                if not row[field].strip():
                    raise ValueError(f"{prefix}: {field} must be nonempty")
            if row["id"] in seen:
                raise ValueError(f"{prefix}: duplicate ID {row['id']!r}")
            seen.add(row["id"])
    if not seen:
        raise ValueError(f"{path}: expected at least one translation record")
    return len(seen)


def check_tasks():
    rows = TASK_ROW.findall((ROOT / "AGENTS.md").read_text(encoding="utf-8"))
    if [number for number, _ in rows] != [f"{number:02}" for number in range(1, 6)]:
        raise ValueError("AGENTS.md must index tasks 01 through 05 exactly once")
    for number, path in rows:
        brief = (ROOT / path).read_text(encoding="utf-8")
        if not brief.startswith(f"# Task {number} ") or "## Acceptance" not in brief:
            raise ValueError(f"{path}: missing matching title or acceptance section")
    return dict(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=("01", "02", "03", "04", "05"))
    parser.add_argument("--translations", type=Path)
    args = parser.parse_args()
    try:
        tasks = check_tasks()
        path = args.translations or ROOT / "tests/fixtures/translations.jsonl"
        count = validate_translations(path)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    if args.task:
        print(f"Task {args.task}: {tasks[args.task]}")
    else:
        print(f"Task briefs verified: {len(tasks)}")
    print(f"Valid translation records: {count} ({path})")


if __name__ == "__main__":
    main()
