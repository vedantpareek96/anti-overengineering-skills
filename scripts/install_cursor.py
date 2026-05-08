#!/usr/bin/env python3
"""Install generated Cursor runtime files into a target directory."""

from __future__ import annotations

from pathlib import Path
import argparse
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "runtimes" / "cursor"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", required=True, help="Target cursor skill/rules directory")
    args = parser.parse_args()

    target = Path(args.target).expanduser().resolve()
    if not SOURCE.exists():
        print("Cursor runtime not found. Run build_runtime_outputs.py first.")
        return 1

    target.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE, target, dirs_exist_ok=True)
    print(f"Installed Cursor runtime to: {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

