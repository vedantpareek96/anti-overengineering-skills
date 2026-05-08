#!/usr/bin/env python3
"""Validate core skill repository quality gates."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"


def find_skill_files() -> list[Path]:
    return sorted(SKILLS_DIR.rglob("SKILL.md"))


def validate_frontmatter(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append("missing YAML frontmatter")
        return errors
    if "\nname:" not in text:
        errors.append("frontmatter missing name")
    if "\ndescription:" not in text:
        errors.append("frontmatter missing description")
    return errors


def validate_line_budget(path: Path, max_lines: int = 220) -> list[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) > max_lines:
        return [f"line budget exceeded ({len(lines)} > {max_lines})"]
    return []


def main() -> int:
    skill_files = find_skill_files()
    if not skill_files:
        print("No skills found.")
        return 1

    failures: list[tuple[Path, str]] = []
    for file_path in skill_files:
        for error in validate_frontmatter(file_path):
            failures.append((file_path, error))
        for error in validate_line_budget(file_path):
            failures.append((file_path, error))

    if failures:
        print("Validation failed:")
        for file_path, error in failures:
            print(f"- {file_path.relative_to(ROOT)}: {error}")
        return 1

    print(f"Validation passed for {len(skill_files)} skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

