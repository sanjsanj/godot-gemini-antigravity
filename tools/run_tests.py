#!/usr/bin/env python3
"""
Sequential Godot 4.8 headless test runner & static test-hygiene auditor.

Fails loudly on ANY Godot `SCRIPT ERROR:` or `ERROR:` line (even when Godot's
--script runner exits 0), enforces per-suite timing budgets, and lints tests/*.gd
for common test-bloat anti-patterns.

Usage:
    python tools/run_tests.py
    python tools/run_tests.py --skip-import
    python tools/run_tests.py --audit-only
    python tools/run_tests.py --godot-exe C:\\path\\to\\Godot_v4.8-stable_win64_console.exe
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import time
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
ROOT_DIR = TOOLS_DIR.parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from godot_env import find_godot_console_exe, load_brand, load_steam_config  # noqa: E402

TEST_FILES = [
    ROOT_DIR / "tests" / "run_tests.gd",
    ROOT_DIR / "tests" / "test_focus_graph.gd",
]

# Hard byte budgets for always-loaded / startup agent docs to prevent token bloat.
DOC_BYTE_BUDGETS: dict[str, int] = {
    "AGENTS.md": 4000,
    "plans/HANDOFF.md": 3000,
    ".agents/skills/godot4/SKILL.md": 4500,
    ".github/copilot-instructions.md": 1500,
}


def audit_test_files() -> bool:
    """Lint test scripts for bloat/unsafe patterns and enforce startup doc byte budgets."""
    print("=== Test-Hygiene & Doc-Budget Static Audit ===")
    failures: list[str] = []
    warnings: list[str] = []

    brand = load_brand()
    sentinel = ROOT_DIR / ".template_sentinel"
    if sentinel.exists():
        slug = str(brand.get("slug", "")).strip()
        title = str(brand.get("title", "")).strip()
        if slug != "untitled-game" or title != "Untitled Game":
            failures.append(
                "Template protection triggered: `.template_sentinel` still exists while `brand.json` "
                f"was customized (title={title!r}, slug={slug!r}). Clone `godot-template` into a new repo "
                "and delete `.template_sentinel` instead of customizing the template in-place."
            )

    real_save = str(brand.get("save_filename", "save.json")).strip()
    forbidden_save_literals = {f'"user://{real_save}"', '"user://save.json"'}

    for path in TEST_FILES:
        if not path.exists():
            failures.append(f"Missing expected test file: {path.relative_to(ROOT_DIR)}")
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        rel = path.relative_to(ROOT_DIR).as_posix()

        for idx, line in enumerate(lines, start=1):
            stripped = line.strip()
            if stripped.startswith("#"):
                continue
            if "_assert_true(true" in line:
                failures.append(f"{rel}:{idx}: Tautological assertion `_assert_true(true, ...)`")
            for bad_save in forbidden_save_literals:
                if bad_save in line:
                    failures.append(f"{rel}:{idx}: Touches real save path {bad_save} instead of a temp path")

    for rel_path, max_bytes in DOC_BYTE_BUDGETS.items():
        doc_path = ROOT_DIR / rel_path
        if not doc_path.exists():
            continue
        size = doc_path.stat().st_size
        if size > max_bytes:
            failures.append(
                f"{rel_path}: {size} bytes exceeds {max_bytes}-byte startup doc budget "
                f"(rotate history to plans/HISTORY.md or route deep gotchas to docs/GODOT_GOTCHAS.md)"
            )

    for w in warnings:
        print(f"  [WARN] {w}")
    for f in failures:
        print(f"  [FAIL] {f}")

    if not failures:
        print("[PASS] Static test-hygiene & doc-budget audit passed.")
    return len(failures) == 0


def _decode_stream(data: str | bytes | None) -> str:
    if isinstance(data, bytes):
        return data.decode("utf-8", errors="replace")
    return data or ""


def run_step(
    godot_exe: Path,
    label: str,
    extra_args: list[str],
    budget_sec: float | None = None,
    timeout_sec: float = 60.0,
) -> tuple[bool, float, str]:
    cmd = [str(godot_exe), "--headless", "--path", str(ROOT_DIR), *extra_args]
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout_sec,
        )
    except subprocess.TimeoutExpired as exc:
        elapsed = time.perf_counter() - t0
        combined = "\n".join(part for part in (_decode_stream(exc.stdout), _decode_stream(exc.stderr)) if part)
        lines = [ln.rstrip() for ln in combined.splitlines() if ln.strip()]
        engine_errors = [
            ln for ln in lines if "SCRIPT ERROR:" in ln or re.match(r"^\s*ERROR:", ln) is not None
        ]
        summary = f"TIMEOUT after {timeout_sec:.0f}s"
        print(f"[FAIL] {label:<24} {elapsed:5.2f}s | {summary}")
        for err in engine_errors[:8]:
            print(f"       {err}")
        return False, elapsed, summary

    elapsed = time.perf_counter() - t0
    combined = "\n".join(part for part in (proc.stdout, proc.stderr) if part)
    lines = [ln.rstrip() for ln in combined.splitlines() if ln.strip()]

    engine_errors = [
        ln for ln in lines if "SCRIPT ERROR:" in ln or re.match(r"^\s*ERROR:", ln) is not None
    ]
    failed_checks = any(
        "ASSERT FAILED:" in ln or re.search(r"\b([1-9]\d*)\s+failures\.", ln) is not None
        for ln in lines
    )

    summary_line = next(
        (ln for ln in reversed(lines) if "Tests finished:" in ln or "Focus graph tests finished:" in ln),
        "clean exit",
    )

    ok = proc.returncode == 0 and not engine_errors and not failed_checks
    budget_note = ""
    if ok and budget_sec is not None and elapsed > budget_sec:
        budget_note = f" [SLOW > {budget_sec:.1f}s budget]"

    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label:<24} {elapsed:5.2f}s | {summary_line}{budget_note}")

    if not ok:
        if proc.returncode != 0:
            print(f"       exit code: {proc.returncode}")
        for err in engine_errors[:8]:
            print(f"       {err}")
        for ln in lines:
            if "ASSERT FAILED:" in ln:
                print(f"       {ln}")

    return ok, elapsed, summary_line


def main() -> int:
    parser = argparse.ArgumentParser(description="Sequential Godot 4.8 test runner & auditor.")
    parser.add_argument("--skip-import", action="store_true", help="Skip `--import --quit` for fast GDScript iteration")
    parser.add_argument("--audit-only", action="store_true", help="Run static test-hygiene audit without launching Godot")
    parser.add_argument("--godot-exe", help="Explicit path to Godot 4.8 console binary")
    args = parser.parse_args()

    audit_ok = audit_test_files()
    if args.audit_only:
        return 0 if audit_ok else 1

    cfg = load_steam_config()
    godot_exe = find_godot_console_exe(cfg, explicit=args.godot_exe)
    if godot_exe is None or not godot_exe.exists():
        raise SystemExit(
            "Godot 4.8 console binary not found. Pass --godot-exe, set GODOT_CONSOLE_EXE, "
            "add godot4 to PATH, or set godot_console_exe in steam/steam_config.json."
        )

    print("\n=== Sequential Headless Godot Verification ===")
    steps: list[tuple[str, list[str], float | None]] = []
    if not args.skip_import:
        steps.append(("import", ["--import", "--quit"], None))
    steps.extend([
        ("run_tests.gd", ["--script", "res://tests/run_tests.gd"], 2.5),
        ("test_focus_graph.tscn", ["res://tests/test_focus_graph.tscn"], 6.5),
        ("boot_quit", ["--quit"], None),
    ])

    all_ok = audit_ok
    total_sec = 0.0
    for label, extra_args, budget in steps:
        step_ok, sec, _ = run_step(godot_exe, label, extra_args, budget)
        total_sec += sec
        if not step_ok:
            all_ok = False
            break

    print(f"\nTotal headless runtime: {total_sec:.2f}s")
    if all_ok:
        try:
            import check_template_update
            check_template_update.maybe_nudge(quiet_if_fresh=True)
        except Exception:
            pass
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
