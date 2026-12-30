#!/usr/bin/env python3
"""Shared environment helpers for Godot 4.8 template projects."""

from __future__ import annotations

import json
import os
import shutil
from pathlib import Path
from typing import Any

TOOLS_DIR = Path(__file__).resolve().parent
ROOT_DIR = TOOLS_DIR.parent
BRAND_PATH = ROOT_DIR / "brand.json"
STEAM_CONFIG_PATH = ROOT_DIR / "steam" / "steam_config.json"


def load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, dict) else {}


def load_brand() -> dict[str, Any]:
    return load_json(BRAND_PATH)


def load_steam_config() -> dict[str, Any]:
    return load_json(STEAM_CONFIG_PATH)


def _safe_exists(p: Path) -> bool:
    try:
        return p.exists()
    except OSError:
        return False


def find_godot_console_exe(
    cfg: dict[str, Any] | None = None,
    explicit: str | None = None,
) -> Path | None:
    if explicit and explicit.strip():
        p = Path(explicit.strip())
        return p if _safe_exists(p) else None

    env_bin = os.environ.get("GODOT_CONSOLE_EXE", "").strip()
    if env_bin:
        p = Path(env_bin)
        if _safe_exists(p):
            return p

    if cfg is None:
        cfg = load_steam_config()
    cfg_bin = str(cfg.get("godot_console_exe", "")).strip()
    if cfg_bin:
        p = Path(cfg_bin)
        if _safe_exists(p):
            return p

    for cmd_name in ("Godot_v4.8-stable_win64_console.exe", "godot4", "godot"):
        found = shutil.which(cmd_name)
        if found:
            return Path(found)

    home = Path.home()
    search_roots = [
        home / "Desktop" / "Godot",
        home / "Downloads",
        Path("C:/Godot"),
        Path("D:/Godot"),
    ]
    for root in search_roots:
        if not _safe_exists(root):
            continue
        for candidate in sorted(root.glob("Godot*console*.exe"), reverse=True):
            if _safe_exists(candidate):
                return candidate
        for candidate in sorted(root.glob("Godot*.exe"), reverse=True):
            if _safe_exists(candidate):
                return candidate

    return None
