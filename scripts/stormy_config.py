#!/usr/bin/env python3
"""Manage Stormy per-user configuration."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path


CONFIG_PATH = Path.home() / ".stormy" / "config.json"
DEFAULT_OBSIDIAN_DIR = Path.home() / "Documents" / "LearningMaster" / "000-Inbox"


def default_config(report_dir: Path | None = None) -> dict:
    return {
        "version": 1,
        "default_report_dir": str((report_dir or DEFAULT_OBSIDIAN_DIR).expanduser().resolve()),
        "default_language": "auto",
        "default_mode": "quick",
    }


def read_config() -> dict | None:
    if not CONFIG_PATH.exists():
        return None
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def write_config(config: dict) -> None:
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    report_dir = Path(config["default_report_dir"]).expanduser()
    report_dir.mkdir(parents=True, exist_ok=True)
    config["default_report_dir"] = str(report_dir.resolve())
    CONFIG_PATH.write_text(
        json.dumps(config, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def init() -> int:
    report_dir = DEFAULT_OBSIDIAN_DIR if DEFAULT_OBSIDIAN_DIR.exists() else Path.cwd()
    config = default_config(report_dir)
    write_config(config)
    print(json.dumps({"config_path": str(CONFIG_PATH), **config}, ensure_ascii=False, indent=2))
    return 0


def show() -> int:
    config = read_config()
    if config is None:
        print(json.dumps({"config_path": str(CONFIG_PATH), "exists": False}, indent=2))
        return 1
    print(json.dumps({"config_path": str(CONFIG_PATH), "exists": True, **config}, ensure_ascii=False, indent=2))
    return 0


def set_default_dir(raw_path: str) -> int:
    report_dir = Path(os.path.expanduser(raw_path))
    config = read_config() or default_config(report_dir)
    config["default_report_dir"] = str(report_dir)
    write_config(config)
    print(json.dumps({"config_path": str(CONFIG_PATH), **config}, ensure_ascii=False, indent=2))
    return 0


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] in {"-h", "--help"}:
        print("Usage: stormy_config.py show|init|set-default-dir <path>")
        return 0

    command = argv[1]
    if command == "show":
        return show()
    if command == "init":
        return init()
    if command == "set-default-dir":
        if len(argv) != 3:
            print("set-default-dir requires a path", file=sys.stderr)
            return 2
        return set_default_dir(argv[2])

    print(f"Unknown command: {command}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
