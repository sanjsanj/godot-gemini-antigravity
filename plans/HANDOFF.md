# Handoff Queue — Planner ↔ Antigravity IDE

Rolling task queue (`<= 3 KB` budget enforced by `tools/run_tests.py`). Rotate older summaries into [`HISTORY.md`](HISTORY.md).

- **Status:** `IDLE` (`IDLE` | `READY_FOR_AG` | `IN_PROGRESS` | `READY_FOR_REVIEW` | `NEEDS_FIX`)
- **Active Batch (1 plan per chat):** None
- **Up Next (Held for Review Gate):** None
- **Last Updated By:** Template Update (`2027-01-02`) — Sequential handoff + automated plan-sizing/release gates

## Batch Rules (Antigravity IDE)
- Keep **Active Batch** strictly to **1 plan/chat** (never auto-start **Up Next**; strictly sequential turns — no tandem runs).
- Implement the active plan, update any listed ripple-effect docs/screenshot scripts, run `python tools/run_tests.py` (and `python tools/capture_screenshots.py` if visual/UI changed), rotate the previous summary into `plans/HISTORY.md`, log out-of-scope observations as `Also Consider (AG):` in **Review Notes**, set `READY_FOR_REVIEW`, commit, and run standalone `git push`.

## Review Rules (Planner)
- During `READY_FOR_REVIEW`, triage every `Also Consider (AG):` bullet, archive approved plans to `plans/completed/`, clear resolved notes (`<= 3 KB`), and queue the next single plan.

## Latest Summary
- *(Latest completed batch summary goes here with commit SHAs and `python tools/run_tests.py` results.)*

## Review Notes
- *(Planner `NEEDS_FIX` directives or `Also Consider (AG):` follow-ups. Clear once triaged.)*
