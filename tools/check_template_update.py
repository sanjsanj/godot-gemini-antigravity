#!/usr/bin/env python3
"""Non-blocking weekly template update checker for template-derived Godot projects.

Stdlib-only, offline-safe, and throttled via `.git/.template_check_cache.json`.
Automatically skips inside the template itself (when `.template_sentinel` exists).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION_FILE = ROOT / ".template_version.json"
SENTINEL_FILE = ROOT / ".template_sentinel"
CACHE_FILE = ROOT / ".git" / ".template_check_cache.json"
DEFAULT_INTERVAL_DAYS = 7
HTTP_TIMEOUT_SEC = 2.5


def _load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _save_json(path: Path, data: dict) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(path.suffix + ".tmp")
        tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        tmp.replace(path)
    except Exception:
        pass


def _find_local_sibling(template_repo: str) -> Path | None:
    repo_name = template_repo.strip().split("/")[-1]
    if not repo_name:
        return None
    sibling = ROOT.parent / repo_name
    if sibling.resolve() == ROOT.resolve():
        return None
    if (sibling / ".git").exists():
        return sibling
    return None


def _git_output(cwd: Path, args: list[str]) -> str | None:
    try:
        res = subprocess.run(
            ["git", *args],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=3,
        )
        if res.returncode == 0:
            return res.stdout.strip()
    except Exception:
        pass
    return None


def _github_get_json(url: str) -> dict | None:
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "godot-template-update-checker",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT_SEC) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return None


def _fetch_upstream_head(template_repo: str, branch: str, offline: bool = False) -> tuple[str | None, str]:
    sibling = _find_local_sibling(template_repo)
    if sibling is not None:
        sha = _git_output(sibling, ["rev-parse", "HEAD"])
        if sha:
            return sha, f"local:{sibling.name}"
    if offline or os.environ.get("CI") or os.environ.get("GITHUB_ACTIONS"):
        return None, "offline"
    data = _github_get_json(f"https://api.github.com/repos/{template_repo}/commits/{branch}")
    if isinstance(data, dict) and isinstance(data.get("sha"), str):
        return data["sha"], "github"
    return None, "unreachable"


def _fetch_changelog(template_repo: str, branch: str, synced_commit: str, offline: bool = False) -> list[str]:
    sibling = _find_local_sibling(template_repo)
    if sibling is not None:
        log_range = f"{synced_commit}..HEAD" if synced_commit else "-n 10"
        args = ["log", "--oneline", "-n", "12", log_range] if synced_commit else ["log", "--oneline", "-n", "10"]
        out = _git_output(sibling, args)
        if out:
            return [ln.strip() for ln in out.splitlines() if ln.strip()]
    if offline:
        return []
    if synced_commit:
        data = _github_get_json(f"https://api.github.com/repos/{template_repo}/compare/{synced_commit}...{branch}")
        if isinstance(data, dict) and isinstance(data.get("commits"), list):
            lines: list[str] = []
            for c in data["commits"][-12:]:
                sha = str(c.get("sha", ""))[:7]
                msg = str((c.get("commit") or {}).get("message", "")).splitlines()[0]
                if sha and msg:
                    lines.append(f"{sha} {msg}")
            return lines
    return []


def maybe_nudge(force: bool = False, quiet_if_fresh: bool = True, offline: bool = False) -> int:
    if not VERSION_FILE.exists():
        return 0
    if SENTINEL_FILE.exists() and not force:
        return 0

    meta = _load_json(VERSION_FILE)
    template_repo = str(meta.get("template_repo", "")).strip()
    branch = str(meta.get("template_branch", "main")).strip() or "main"
    synced_commit = str(meta.get("synced_commit", "")).strip()
    synced_date = str(meta.get("synced_date", "")).strip() or "unknown date"
    interval_days = max(1, int(meta.get("check_interval_days", DEFAULT_INTERVAL_DAYS)))
    if not template_repo:
        return 0

    now = time.time()
    cache = _load_json(CACHE_FILE)
    if not force:
        snooze_until = float(cache.get("snooze_until", 0.0))
        last_checked = float(cache.get("last_checked", 0.0))
        if now < snooze_until or (now - last_checked) < interval_days * 86400.0:
            if not quiet_if_fresh:
                print(f"[INFO] Template check skipped (next check in <= {interval_days}d; pass --force to check now).")
            return 0

    upstream_sha, source = _fetch_upstream_head(template_repo, branch, offline=offline)
    cache["last_checked"] = now
    if upstream_sha:
        cache["last_upstream_sha"] = upstream_sha
    _save_json(CACHE_FILE, cache)

    if not upstream_sha:
        if not quiet_if_fresh:
            print(f"[INFO] Could not reach {template_repo} ({source}); skipping template update check.")
        return 0

    if synced_commit and upstream_sha.startswith(synced_commit):
        if not quiet_if_fresh:
            print(f"[OK] Up to date with {template_repo} ({upstream_sha[:7]} via {source}).")
        return 0

    print(
        f"\n[INFO] Template update available ({template_repo} has newer commits since {synced_date}).\n"
        f"       Run `python tools/check_template_update.py --changelog` to preview, "
        f"`--mark-synced` after updating, or `--snooze {interval_days}` to dismiss."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Check for upstream Godot template updates.")
    parser.add_argument("--force", action="store_true", help="Ignore 7-day throttle and check now")
    parser.add_argument("--offline", action="store_true", help="Skip GitHub API check (local sibling only)")
    parser.add_argument("--changelog", action="store_true", help="Show commit titles since synced_commit")
    parser.add_argument("--mark-synced", action="store_true", help="Update .template_version.json to upstream HEAD")
    parser.add_argument("--snooze", type=int, metavar="DAYS", help="Snooze template update nudges for N days")
    args = parser.parse_args()

    if not VERSION_FILE.exists():
        print("[INFO] No .template_version.json found in repo root.")
        return 0

    meta = _load_json(VERSION_FILE)
    template_repo = str(meta.get("template_repo", "")).strip()
    branch = str(meta.get("template_branch", "main")).strip() or "main"
    synced_commit = str(meta.get("synced_commit", "")).strip()

    if args.snooze is not None:
        days = max(1, args.snooze)
        cache = _load_json(CACHE_FILE)
        cache["snooze_until"] = time.time() + days * 86400.0
        _save_json(CACHE_FILE, cache)
        print(f"[OK] Snoozed template update nudges for {days} day(s).")
        return 0

    if args.mark_synced:
        if SENTINEL_FILE.exists():
            sha = _git_output(ROOT, ["rev-parse", "HEAD"])
        else:
            sha, _ = _fetch_upstream_head(template_repo, branch, offline=args.offline)
        if not sha:
            print(f"[WARN] Could not resolve upstream HEAD for {template_repo}.")
            return 1
        meta["synced_commit"] = sha
        meta["synced_date"] = dt.date.today().isoformat()
        _save_json(VERSION_FILE, meta)
        print(f"[OK] Marked synced with {template_repo} @ {sha[:7]} ({meta['synced_date']}).")
        return 0

    if args.changelog:
        lines = _fetch_changelog(template_repo, branch, synced_commit, offline=args.offline)
        if not lines:
            print(f"[INFO] No newer commits found (or {template_repo} unreachable).")
            return 0
        print(f"=== Recent updates in {template_repo} (since {synced_commit[:7] or 'initial'}) ===")
        for ln in lines:
            print(f"  - {ln}")
        return 0

    return maybe_nudge(force=args.force, quiet_if_fresh=False, offline=args.offline)


if __name__ == "__main__":
    raise SystemExit(main())
