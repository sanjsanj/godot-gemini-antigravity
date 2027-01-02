# Handoff Queue — Planner ↔ Antigravity IDE

Rolling task queue (`<= 3 KB` budget enforced by `tools/run_tests.py`). Rotate older summaries into [`HISTORY.md`](HISTORY.md).

- **Status:** `IDLE` (`IDLE` | `READY_FOR_AG` | `IN_PROGRESS` | `READY_FOR_REVIEW` | `NEEDS_FIX`)
- **Active Batch (1 plan per AG chat):** None
- **Up Next (Held for Review Gate):** None
- **Last Updated By:** Template Update (`2027-01-02`) — Enforce 1 plan per Active Batch / AG chat

## Batch Rules (Antigravity IDE)
- Keep **Active Batch** strictly to **1 plan per Antigravity IDE chat** — even for sequential lettered subplans (`0XXa`, `0XXb`). Hold remaining subplans in **Up Next** until the active plan is reviewed and approved, so every AG chat stays compact and saves tokens (1 verified commit per plan; run `python tools/run_tests.py` + `capture_screenshots.py` for UI/visual edits). Stop and hand back if a plan fails or hits a blocker.
- Reuse any pre-staged assets created by the Planner (listed in each plan) instead of regenerating them, keeping AG tokens focused on code and verification.
- Never auto-start **Up Next** plans. On completion, replace **Latest Summary** below (moving prior entries to `plans/HISTORY.md`), roll any out-of-scope **"Also Consider"** observations (edge cases, polish ideas, UX tweaks, tech debt, or follow-up risks spotted while coding) into **Review Notes** tagged `Also Consider (AG):` (clearing any resolved prior notes), set `READY_FOR_REVIEW`, commit, and run standalone `git push`. Move approved plans to `plans/completed/`.

## Review Rules (Planner)
- During `READY_FOR_REVIEW`, explicitly triage every `Also Consider (AG):` bullet in **Review Notes** so nothing is dropped: (1) fix now (`NEEDS_FIX` or a new numbered plan), (2) defer to `plans/ROADMAP.md`, (3) record as a guardrail/gotcha (`AGENTS.md` / `docs/GODOT_GOTCHAS.md` / ADR), or (4) explicitly dismiss with a brief reason. Clear resolved notes once triaged to stay under `3 KB`.

## Latest Summary
- *(Latest completed batch summary goes here with commit SHAs and `python tools/run_tests.py` results.)*

## Review Notes
- *(Planner `NEEDS_FIX` directives, or AG `Also Consider (AG):` follow-ups for Planner triage during `READY_FOR_REVIEW`. Clear once triaged.)*
