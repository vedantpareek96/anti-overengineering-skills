#!/usr/bin/env python3
"""Generate runtime projections for Claude and Cursor."""

from __future__ import annotations

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
RUNTIMES = ROOT / "runtimes"


def reset_dir(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)


def copy_tree(src: Path, dst: Path) -> None:
    if not src.exists():
        return
    shutil.copytree(src, dst, dirs_exist_ok=True)


def build_claude() -> None:
    claude_root = RUNTIMES / "claude"
    reset_dir(claude_root)
    (claude_root / "skills").mkdir(parents=True, exist_ok=True)
    (claude_root / "commands").mkdir(parents=True, exist_ok=True)

    copy_tree(ROOT / "skills", claude_root / "skills")
    copy_tree(ROOT / "commands", claude_root / "commands")
    copy_tree(ROOT / "catalog", claude_root / "catalog")


def build_cursor() -> None:
    cursor_root = RUNTIMES / "cursor"
    reset_dir(cursor_root)
    (cursor_root / "skills").mkdir(parents=True, exist_ok=True)
    (cursor_root / "commands").mkdir(parents=True, exist_ok=True)

    copy_tree(ROOT / "skills", cursor_root / "skills")
    copy_tree(ROOT / "commands", cursor_root / "commands")
    copy_tree(ROOT / "catalog", cursor_root / "catalog")


def main() -> None:
    build_claude()
    build_cursor()
    print("Runtime outputs generated:")
    print("- runtimes/claude")
    print("- runtimes/cursor")


if __name__ == "__main__":
    main()

