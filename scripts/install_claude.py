#!/usr/bin/env python3
"""Install generated Claude runtime files into a target directory."""

from __future__ import annotations

from pathlib import Path
import argparse
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "runtimes" / "claude"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", required=True, help="Target skill directory")
    args = parser.parse_args()

    target = Path(args.target).expanduser().resolve()
    if not SOURCE.exists():
        print("Claude runtime not found. Run build_runtime_outputs.py first.")
        return 1

    target.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE, target, dirs_exist_ok=True)
    print(f"Installed Claude runtime to: {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

