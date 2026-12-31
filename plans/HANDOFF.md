# Handoff Queue — Planner ↔ Antigravity IDE

Rolling task queue (`<= 3 KB` budget enforced by `tools/run_tests.py`). Rotate older summaries into [`HISTORY.md`](HISTORY.md).

- **Status:** `IDLE` (`IDLE` | `READY_FOR_AG` | `IN_PROGRESS` | `READY_FOR_REVIEW` | `NEEDS_FIX`)
- **Active Batch (in order):** None
- **Up Next (Held for Review Gate):** None
- **Last Updated By:** Template Init (`2026-12-23`)

## Batch Rules (Antigravity IDE)
- Keep **Active Batch** strictly to tightly coupled plans (one verified commit per plan; run `python tools/run_tests.py` + `capture_screenshots.py` for UI/visual edits). Do **not** run multiple unrelated tasks in one AG chat—split unrelated tasks into separate fresh chats to save tokens. Stop and hand back if a plan fails or hits a blocker.
- Reuse any pre-staged assets created by the Planner (listed in each plan) instead of regenerating them, keeping AG tokens focused on code and verification.
- Never auto-start **Up Next** plans. On completion, replace **Latest Summary** below (moving prior entries to `plans/HISTORY.md`), set `READY_FOR_REVIEW`, commit, and run standalone `git push`. Move approved plans to `plans/completed/`.

## Latest Summary
- *(Latest completed batch summary goes here with commit SHAs and `python tools/run_tests.py` results.)*

## Review Notes
- *(None)*
