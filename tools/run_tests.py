#!/usr/bin/env python3
"""
Sequential Godot 4.8 headless test runner & static hygiene auditor.

Fails loudly on ANY Godot `SCRIPT ERROR:` or `ERROR:` line (even when Godot's
--script runner exits 0), enforces per-suite timing budgets, startup doc byte
budgets, active plan size/target-file caps, optional UI boundary patterns, and
lints tests/*.gd and tests/suites/*.gd for common test-bloat anti-patterns.

Usage:
    python tools/run_tests.py
    python tools/run_tests.py --skip-import
    python tools/run_tests.py --audit-only
    python tools/run_tests.py --godot-exe C:\\path\\to\\Godot_v4.8-stable_win64_console.exe
"""

from __future__ import annotations

import argparse
from collections.abc import Iterator
from contextlib import contextmanager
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

# Active coding plan budgets (enforced on top-level plans/*.md, excluding meta docs & completed/).
ACTIVE_PLAN_MAX_BYTES = 5632  # 5.5 KB
ACTIVE_PLAN_MAX_TARGET_FILES = 6
PLAN_META_FILES = {"HANDOFF.md", "HISTORY.md", "README.md", "ROADMAP.md"}

_TARGET_FILES_HEADER_RE = re.compile(r"^\s*-\s+\*\*Target files:\*\*\s*(.*)$", re.IGNORECASE)
_INDENTED_BULLET_RE = re.compile(r"^\s{2,}[-*]\s+(.+)$")
_SWEEP_COMMENT_RE = re.compile(r"(?<!`)<!--\s*plan-sweep-ok\s*-->(?!`)", re.IGNORECASE)
_SWEEP_FIELD_RE = re.compile(
    r"^\s*(?:-\s*)?\*{0,2}Scripted sweep\*{0,2}\s*:\s*\*{0,2}\s*`?yes`?\b",
    re.IGNORECASE | re.MULTILINE,
)

# Optional project-specific UI boundary lint hook.
# Populate in a derived project to forbid direct calls (e.g., `Steam.*`) inside UI scripts:
#   UI_BOUNDARY_DIRS = ("src/ui", "scenes")
#   FORBIDDEN_UI_PATTERNS = [(re.compile(r"\bSteam\.[A-Za-z_]"), "Route Steam calls through SteamBridge.")]
UI_BOUNDARY_DIRS: tuple[str, ...] = ()
FORBIDDEN_UI_PATTERNS: list[tuple[re.Pattern[str], str]] = []


def _parse_plan_target_files(lines: list[str]) -> tuple[bool, list[str]]:
    """Parse `- **Target files:**` header supporting both inline and indented bullet lists."""
    for idx, line in enumerate(lines):
        match = _TARGET_FILES_HEADER_RE.match(line)
        if not match:
            continue
        targets: list[str] = []
        inline_rest = match.group(1).strip()
        if inline_rest:
            spans = re.findall(r"`([^`]+)`", inline_rest)
            candidates = spans if spans else inline_rest.split(",")
            for entry in candidates:
                cleaned = entry.strip()
                if cleaned and cleaned.lower() not in {"none", "n/a"}:
                    targets.append(cleaned)
        for next_line in lines[idx + 1 :]:
            bullet_match = _INDENTED_BULLET_RE.match(next_line)
            if not bullet_match:
                break
            bullet_body = bullet_match.group(1).strip()
            backtick_match = re.search(r"`([^`]+)`", bullet_body)
            if backtick_match:
                candidate = backtick_match.group(1).strip()
            else:
                candidate = re.split(r"\s*(?:—|--)\s*", bullet_body, maxsplit=1)[0].strip()
            if candidate and candidate.lower() not in {"none", "n/a"}:
                targets.append(candidate)
        return True, targets
    return False, []


def _audit_active_plans(plans_dir: Path) -> tuple[list[str], list[str]]:
    """Audit active top-level plans/*.md for byte size, Target files header, and file count."""
    failures: list[str] = []
    warnings: list[str] = []
    if not plans_dir.exists():
        return failures, warnings

    for plan_path in sorted(plans_dir.glob("*.md")):
        if plan_path.name in PLAN_META_FILES:
            continue
        try:
            rel = plan_path.relative_to(ROOT_DIR).as_posix()
        except ValueError:
            rel = plan_path.name

        size = plan_path.stat().st_size
        text = plan_path.read_text(encoding="utf-8")
        sweep_ok = bool(_SWEEP_COMMENT_RE.search(text) or _SWEEP_FIELD_RE.search(text))

        if size > ACTIVE_PLAN_MAX_BYTES and not sweep_ok:
            failures.append(
                f"{rel}: {size} bytes exceeds {ACTIVE_PLAN_MAX_BYTES}-byte active plan budget (5.5 KB). "
                "Split into lettered subplans (0XXa / 0XXb) or add `<!-- plan-sweep-ok -->` for scripted sweeps."
            )

        has_header, targets = _parse_plan_target_files(text.splitlines())
        if not has_header:
            failures.append(
                f"{rel}: Missing required `- **Target files:**` header (see plans/README.md)."
            )
        elif len(targets) == 0:
            failures.append(
                f"{rel}: `- **Target files:**` header lists 0 target files."
            )
        elif len(targets) > ACTIVE_PLAN_MAX_TARGET_FILES and not sweep_ok:
            failures.append(
                f"{rel}: Lists {len(targets)} target files (max {ACTIVE_PLAN_MAX_TARGET_FILES}). "
                "Split into lettered subplans (0XXa / 0XXb) or add `<!-- plan-sweep-ok -->` for scripted sweeps."
            )

    return failures, warnings


def _audit_ui_boundaries() -> list[str]:
    """Enforce optional project-specific UI boundary patterns."""
    if not UI_BOUNDARY_DIRS or not FORBIDDEN_UI_PATTERNS:
        return []
    failures: list[str] = []
    seen: set[Path] = set()
    for rel_dir in UI_BOUNDARY_DIRS:
        d = ROOT_DIR / rel_dir
        if not d.exists():
            continue
        for ui_path in sorted(d.rglob("*.gd")):
            if ui_path in seen:
                continue
            seen.add(ui_path)
            rel = ui_path.relative_to(ROOT_DIR).as_posix()
            for idx, line in enumerate(ui_path.read_text(encoding="utf-8").splitlines(), start=1):
                stripped = line.strip()
                if stripped.startswith("#"):
                    continue
                code_part = line.split("#", 1)[0]
                for pattern, hint in FORBIDDEN_UI_PATTERNS:
                    if pattern.search(code_part):
                        failures.append(f"{rel}:{idx}: UI boundary violation — {hint}")
    return failures


def audit_test_files() -> bool:
    """Lint test scripts, enforce startup doc byte budgets, and audit active plan sizing."""
    print("=== Test-Hygiene, Plan-Sizing & Doc-Budget Static Audit ===")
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

    suites_dir = ROOT_DIR / "tests" / "suites"
    audit_paths = TEST_FILES + (sorted(suites_dir.glob("*.gd")) if suites_dir.exists() else [])
    for path in audit_paths:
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

    failures.extend(_audit_ui_boundaries())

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

    plan_failures, plan_warnings = _audit_active_plans(ROOT_DIR / "plans")
    warnings.extend(plan_warnings)
    failures.extend(plan_failures)

    for w in warnings:
        print(f"  [WARN] {w}")
    for f in failures:
        print(f"  [FAIL] {f}")

    if not failures:
        print("[PASS] Static test-hygiene, plan-sizing & doc-budget audit passed.")
    return len(failures) == 0


def _decode_stream(data: str | bytes | None) -> str:
    if isinstance(data, bytes):
        return data.decode("utf-8", errors="replace")
    return data or ""


@contextmanager
def _suppress_editor_open_scripts() -> Iterator[None]:
    """Temporarily clear saved ScriptEditor tabs so headless --import won't spawn an external editor."""
    layout_path = ROOT_DIR / ".godot" / "editor" / "editor_layout.cfg"
    if not layout_path.exists():
        yield
        return

    original = layout_path.read_text(encoding="utf-8")
    patched = re.sub(r"^open_scripts=.*$", "open_scripts=[]", original, flags=re.MULTILINE)
    patched = re.sub(r"^selected_script=.*$", 'selected_script=""', patched, flags=re.MULTILINE)
    if patched == original:
        yield
        return

    layout_path.write_text(patched, encoding="utf-8")
    try:
        yield
    finally:
        layout_path.write_text(original, encoding="utf-8")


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
        if label == "import":
            with _suppress_editor_open_scripts():
                step_ok, sec, _ = run_step(godot_exe, label, extra_args, budget)
        else:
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
