#!/usr/bin/env python3
"""Repeatable Windows/Linux release export, hygiene audit & smoke-test CLI."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from godot_env import ROOT_DIR, find_godot_console_exe, load_brand  # noqa: E402

EXPORT_PRESETS_PATH = ROOT_DIR / "export_presets.cfg"
PROJECT_GODOT_PATH = ROOT_DIR / "project.godot"
NOTICES_PATH = ROOT_DIR / "THIRD_PARTY_NOTICES.txt"
RELEASE_DIR = ROOT_DIR / "builds" / "release"

REQUIRED_EXCLUDES = (
    "tests/*",
    "tools/*",
    "steam/*",
    "builds/*",
    "docs/*",
    "plans/*",
    "PLAYTEST_NOTES.md",
    "steam_appid.txt",
)

FORBIDDEN_LEAKS = ("steam_appid.txt", "tests", "plans", "tools")


def _get_platforms() -> dict[str, dict[str, str]]:
    brand = load_brand()
    slug = str(brand.get("slug", "game")).strip() or "game"
    return {
        "windows": {
            "preset": "Windows Desktop",
            "output": f"builds/release/windows/{slug}.exe",
        },
        "linux": {
            "preset": "Linux / Steam Deck",
            "output": f"builds/release/linux/{slug}.x86_64",
        },
    }


def _strip_quotes(val: str) -> str:
    s = val.strip()
    if len(s) >= 2 and s[0] == '"' and s[-1] == '"':
        return s[1:-1]
    return s


def _toggle_in_string(text: str, in_string: bool) -> bool:
    """Track unescaped double-quote state across Godot .cfg multi-line strings."""
    escaped = False
    for ch in text:
        if escaped:
            escaped = False
        elif ch == "\\":
            escaped = True
        elif ch == '"':
            in_string = not in_string
    return in_string


def _parse_godot_cfg(path: Path) -> dict[str, dict[str, str]]:
    """Parse a Godot .cfg file safely, ignoring ':' and '=' inside quoted multi-line strings."""
    sections: dict[str, dict[str, str]] = {}
    current_sec = ""
    in_string = False
    for raw_line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if in_string:
            in_string = _toggle_in_string(raw_line, in_string)
            continue
        stripped = raw_line.strip()
        if not stripped or stripped.startswith(";") or stripped.startswith("#"):
            continue
        if stripped.startswith("[") and stripped.endswith("]"):
            current_sec = stripped[1:-1].strip()
            sections.setdefault(current_sec, {})
            continue
        if "=" not in stripped:
            continue
        key, val = stripped.split("=", 1)
        key = key.strip()
        val = val.strip()
        in_string = _toggle_in_string(val, False)
        if current_sec:
            sections.setdefault(current_sec, {})[key] = val
    return sections


def audit_config(platforms: dict[str, dict[str, str]]) -> list[str]:
    """Validate export_presets.cfg, project.godot, and THIRD_PARTY_NOTICES.txt."""
    issues: list[str] = []

    if not NOTICES_PATH.exists() or NOTICES_PATH.stat().st_size == 0:
        issues.append("Missing or empty THIRD_PARTY_NOTICES.txt at repo root.")

    if not PROJECT_GODOT_PATH.exists():
        issues.append("Missing project.godot.")
    else:
        proj_txt = PROJECT_GODOT_PATH.read_text(encoding="utf-8", errors="replace")
        if "config/steam_enable_in_editor=true" in proj_txt:
            issues.append("project.godot has config/steam_enable_in_editor=true (must be false).")

    if not EXPORT_PRESETS_PATH.exists():
        issues.append("Missing export_presets.cfg (create Windows Desktop and Linux / Steam Deck presets).")
        return issues

    cfg = _parse_godot_cfg(EXPORT_PRESETS_PATH)

    found_presets: dict[str, str] = {}
    for sec, kv in cfg.items():
        if sec.startswith("preset.") and not sec.endswith(".options"):
            pname = _strip_quotes(kv.get("name", ""))
            if pname:
                found_presets[pname] = sec

    for plat, meta in platforms.items():
        preset_name = meta["preset"]
        sec = found_presets.get(preset_name)
        if not sec:
            issues.append(f"export_presets.cfg missing preset '{preset_name}' ({plat}).")
            continue
        raw_excl = _strip_quotes(cfg.get(sec, {}).get("exclude_filter", ""))
        excl_set = {tok.strip() for tok in raw_excl.split(",") if tok.strip()}
        missing_excl = [pat for pat in REQUIRED_EXCLUDES if pat not in excl_set]
        if missing_excl:
            issues.append(
                f"Preset '{preset_name}' exclude_filter missing: {', '.join(missing_excl)}"
            )
        opt_sec = f"{sec}.options"
        if opt_sec in cfg:
            cw = cfg[opt_sec].get("debug/export_console_wrapper", "").strip()
            if cw not in ("0", "false"):
                issues.append(
                    f"Preset '{preset_name}' debug/export_console_wrapper={cw!r} (expected 0)."
                )

    return issues


def check_release_leaks(target_dir: Path) -> list[str]:
    """Ensure no dev-only files or folders leaked into builds/release/."""
    leaks: list[str] = []
    if not target_dir.exists():
        return leaks
    for root, dirs, files in os.walk(target_dir):
        rel_root = Path(root).relative_to(target_dir)
        for d in dirs:
            if d in FORBIDDEN_LEAKS:
                leaks.append(str(rel_root / d))
        for f in files:
            if f in FORBIDDEN_LEAKS:
                leaks.append(str(rel_root / f))
    return leaks


def run_godot_import(godot_exe: Path) -> int:
    print(f"[import] Running headless --import via {godot_exe} ...")
    res = subprocess.run(
        [str(godot_exe), "--headless", "--path", str(ROOT_DIR), "--import", "--quit"],
        capture_output=True,
        text=True,
        timeout=180,
    )
    if res.returncode != 0:
        print(res.stdout)
        print(res.stderr, file=sys.stderr)
    return res.returncode


def export_platform(godot_exe: Path, plat: str, meta: dict[str, str]) -> tuple[bool, str]:
    out_path = ROOT_DIR / meta["output"]
    out_path.parent.mkdir(parents=True, exist_ok=True)
    print(f"[export:{plat}] Exporting '{meta['preset']}' -> {out_path.relative_to(ROOT_DIR)} ...")
    res = subprocess.run(
        [
            str(godot_exe),
            "--headless",
            "--path",
            str(ROOT_DIR),
            "--export-release",
            meta["preset"],
            str(out_path),
        ],
        capture_output=True,
        text=True,
        timeout=300,
    )
    combined = (res.stdout + "\n" + res.stderr).strip()
    if res.returncode != 0 or not out_path.exists():
        if "export template" in combined.lower() or "template not found" in combined.lower():
            return (
                False,
                f"Godot export template missing for '{meta['preset']}'. "
                "Install matching Godot 4.8 export templates in Editor -> Manage Export Templates.",
            )
        return False, combined[-1200:] if combined else f"Export exited {res.returncode}."

    shutil.copy2(NOTICES_PATH, out_path.parent / NOTICES_PATH.name)
    leaks = check_release_leaks(out_path.parent)
    if leaks:
        return False, f"Dev files leaked into {out_path.parent}: {', '.join(leaks)}"
    return True, f"Exported {out_path.relative_to(ROOT_DIR)} + {NOTICES_PATH.name}"


def smoke_test_windows(exe_path: Path) -> tuple[bool, str]:
    if sys.platform != "win32":
        return True, "Skipped Windows binary smoke test (non-Windows host)."
    if not exe_path.exists():
        return False, f"Missing Windows binary: {exe_path}"
    print(f"[smoke] Launching {exe_path.relative_to(ROOT_DIR)} --headless --quit ...")
    try:
        res = subprocess.run(
            [str(exe_path), "--headless", "--quit"],
            cwd=str(exe_path.parent),
            capture_output=True,
            text=True,
            timeout=30,
        )
    except subprocess.TimeoutExpired:
        return False, "Windows release smoke test timed out after 30s."
    if res.returncode != 0:
        return False, f"Smoke test exited {res.returncode}: {(res.stderr or res.stdout)[-600:]}"
    return True, "Windows release smoke test PASS (--headless --quit)."


def main() -> int:
    parser = argparse.ArgumentParser(description="Export and verify Godot 4.8 release builds.")
    parser.add_argument(
        "--platform",
        choices=("windows", "linux", "all"),
        default="all",
        help="Target platform(s) to export (default: all).",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Audit export_presets.cfg, project.godot, notices & leak checks without exporting.",
    )
    parser.add_argument(
        "--skip-smoke",
        action="store_true",
        help="Skip the post-export Windows headless smoke check.",
    )
    parser.add_argument("--godot", default=None, help="Explicit path to Godot console executable.")
    args = parser.parse_args()

    platforms = _get_platforms()
    issues = audit_config(platforms)
    leaks = check_release_leaks(RELEASE_DIR)
    if leaks:
        issues.append(f"Dev files leaked in builds/release/: {', '.join(leaks)}")

    if issues:
        print("Release hygiene audit FAILED:")
        for item in issues:
            print(f"  - {item}")
        return 1

    print("Release hygiene audit PASS (export_presets.cfg, project.godot, THIRD_PARTY_NOTICES.txt).")
    godot_exe = find_godot_console_exe(explicit=args.godot)
    if args.check_only:
        print(f"Godot console binary: {godot_exe if godot_exe else 'NOT FOUND (set GODOT_CONSOLE_EXE)'}")
        return 0

    if godot_exe is None:
        print("ERROR: Could not locate Godot console binary. Set GODOT_CONSOLE_EXE or pass --godot.", file=sys.stderr)
        return 2

    if run_godot_import(godot_exe) != 0:
        print("ERROR: Headless --import failed.", file=sys.stderr)
        return 2

    targets = ["windows", "linux"] if args.platform == "all" else [args.platform]
    had_failure = False
    for plat in targets:
        ok, msg = export_platform(godot_exe, plat, platforms[plat])
        print(f"[export:{plat}] {'OK' if ok else 'FAIL'}: {msg}")
        if not ok:
            had_failure = True

    if not had_failure and "windows" in targets and not args.skip_smoke:
        ok, msg = smoke_test_windows(ROOT_DIR / platforms["windows"]["output"])
        print(f"[smoke] {'OK' if ok else 'FAIL'}: {msg}")
        if not ok:
            had_failure = True

    return 1 if had_failure else 0


if __name__ == "__main__":
    raise SystemExit(main())
