#!/usr/bin/env python3
"""
Programmatic starter brand asset generator driven by brand.json (100% vector/math, zero AI art).

Generates:
  - icon.svg (512x512 geometric emblem using brand.json palette)

Usage:
    python tools/build_brand_assets.py
"""

from __future__ import annotations

import html
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
ROOT_DIR = TOOLS_DIR.parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from godot_env import load_brand  # noqa: E402


def build_icon_svg(brand: dict) -> str:
    palette = brand.get("palette", {})
    bg = palette.get("background", "#060B14")
    primary = palette.get("primary", "#38BDF8")
    accent = palette.get("accent", "#FFE06B")
    success = palette.get("success", "#6EE7B7")
    title = str(brand.get("title", "Game")).strip() or "G"
    monogram = html.escape(title[0].upper())

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <radialGradient id="bgGlow" cx="50%" cy="45%" r="60%">
      <stop offset="0%" stop-color="{primary}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="1"/>
    </radialGradient>
    <linearGradient id="ringGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{primary}"/>
      <stop offset="50%" stop-color="{accent}"/>
      <stop offset="100%" stop-color="{success}"/>
    </linearGradient>
  </defs>
  <rect width="512" height="512" rx="96" fill="{bg}"/>
  <rect width="512" height="512" rx="96" fill="url(#bgGlow)"/>
  <circle cx="256" cy="256" r="168" fill="none" stroke="url(#ringGrad)" stroke-width="18"/>
  <circle cx="256" cy="256" r="124" fill="none" stroke="{primary}" stroke-opacity="0.35" stroke-width="4"/>
  <text x="256" y="294" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="168" font-weight="700" fill="{accent}">{monogram}</text>
</svg>
"""


def main() -> int:
    brand = load_brand()
    icon_path = ROOT_DIR / "icon.svg"
    icon_path.write_text(build_icon_svg(brand), encoding="utf-8")
    print(f"[PASS] Generated programmatic icon: {icon_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
