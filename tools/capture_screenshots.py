#!/usr/bin/env python3
"""
Render gameplay & UI screenshots via Godot 4.8 windowed GPU renderer.

Usage:
    python tools/capture_screenshots.py
    python tools/capture_screenshots.py --preset 21x9
    python tools/capture_screenshots.py --preset all
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
ROOT_DIR = TOOLS_DIR.parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from godot_env import find_godot_console_exe, load_steam_config  # noqa: E402

EXPECTED_SHOTS = [
    "00_main.png",
]

RESOLUTION_PRESETS = {
    "16x10": "1280x800",
    "16x9": "1600x900",
    "1080p": "1920x1080",
    "21x9": "1680x720",
    "32x9": "1920x540",
    "4x3": "1024x768",
}


def capture_one(godot_exe: Path, out_dir: Path, resolution: str) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["SCREENSHOT_OUT_DIR"] = str(out_dir)

    cmd = [
        str(godot_exe),
        "--windowed",
        "--resolution",
        resolution,
        "--path",
        str(ROOT_DIR),
        "res://tests/capture_screenshots.tscn",
    ]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, env=env, check=True)

    missing = [name for name in EXPECTED_SHOTS if not (out_dir / name).exists() or (out_dir / name).stat().st_size < 1024]
    if missing:
        raise SystemExit(f"Missing or empty screenshots in {out_dir}: {missing}")

    print(f"[PASS] Captured {len(EXPECTED_SHOTS)} screenshot(s) ({resolution}) cleanly in {out_dir}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Capture GPU screenshots for this Godot 4.8 project.")
    parser.add_argument("--out", default="builds/screenshots", help="Output folder relative to repo root")
    parser.add_argument("--resolution", default="1280x800", help="Window resolution WxH (default: 1280x800)")
    parser.add_argument(
        "--preset",
        choices=[*RESOLUTION_PRESETS.keys(), "all"],
        default=None,
        help="Capture an aspect-ratio preset or 'all' presets sequentially into subfolders",
    )
    parser.add_argument("--godot-exe", help="Explicit path to Godot 4.8 console binary")
    args = parser.parse_args()

    cfg = load_steam_config()
    godot_exe = find_godot_console_exe(cfg, explicit=args.godot_exe)
    if godot_exe is None or not godot_exe.exists():
        raise SystemExit(
            "Godot 4.8 console binary not found. Pass --godot-exe, set GODOT_CONSOLE_EXE, "
            "add godot4 to PATH, or set godot_console_exe in steam/steam_config.json."
        )

    base_out = (ROOT_DIR / args.out).resolve()
    if args.preset == "all":
        for name, res in RESOLUTION_PRESETS.items():
            capture_one(godot_exe, base_out / name, res)
    elif args.preset is not None:
        capture_one(godot_exe, base_out, RESOLUTION_PRESETS[args.preset])
    else:
        capture_one(godot_exe, base_out, args.resolution)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
