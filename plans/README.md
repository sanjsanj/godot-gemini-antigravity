# Coding Task Plans

Implementation specs authored here are handed off to **Antigravity IDE** to implement, verify with `python tools/run_tests.py`, commit cleanly, and run standalone `git push`.

- **Seed contract:** [`../SEED.md`](../SEED.md)
- **Product & dev roadmap:** [`ROADMAP.md`](ROADMAP.md)
- **Playtest triage scratchpad:** [`../PLAYTEST_NOTES.md`](../PLAYTEST_NOTES.md)
- **Architecture reference:** [`../docs/ARCHITECTURE.md`](../docs/ARCHITECTURE.md)
- **Project rules & guardrails:** [`../AGENTS.md`](../AGENTS.md)
- **Naming convention:** `<number>-<short-kebab-slug>.md` (e.g., `001-core-loop-vertical-slice.md`), or `<number><letter>-<short-kebab-slug>.md` (e.g., `007a-...`, `007b-...`) for subplans.
- **Folder layout:** Keep active and upcoming todo plans directly in `plans/` alongside [`HANDOFF.md`](HANDOFF.md). Once a plan is implemented and approved, move it into [`completed/`](completed/) so `plans/` stays uncluttered. Keep `HANDOFF.md` under its `3 KB` rolling-queue budget by rotating older summaries into [`HISTORY.md`](HISTORY.md).

## Plan Sizing & Chunking
- **Decoupled Planner ↔ AG Role:** The Planner authors focused plans, pre-stages static assets/data, and commits all tracked doc/asset changes **locally** (no direct app source-code edits unless explicitly requested, and no `git push`). Antigravity IDE implements the Active Batch, runs `tools/run_tests.py` + `tools/capture_screenshots.py`, commits, and pushes.
- **Hard Plan-Sizing & Split Gate:** Keep every active plan **`<= 5.5 KB`** and **`<= 6` target files** (doc-sync files live in `## Ripple Effects`). Automatically split into lettered subplans (`007a`, `007b`) whenever a task spans `> 6` target files, `2+` distinct UI screens, or `3+` independent features. Never fold review tweaks into an already-full (`6`-file) upcoming plan—queue a separate small polish plan or split first. Each chunk must leave the repo in a clean, passing state; do not over-split small, tightly coupled changes.
- **Strict 1-Plan-Per-AG-Chat Rule:** Queue **only 1 plan** in **Active Batch** in [`HANDOFF.md`](HANDOFF.md) per Antigravity IDE chat—even for sequential lettered subplans (`007a` then `007b`). Hold later plans in **Up Next (Held — do NOT auto-start)** until the active plan is reviewed and approved so every coding chat stays compact and token-efficient.
- **Mechanical Sweeps:** When a repetitive change spans `>= 6` files (e.g., borderless/stylebox sweep, token rename), specify a one-shot Python transform script in the plan instead of editing each file manually.
- **Exact Symbols & Anchors First:** List exact `path/to/file.gd` targets and function/symbol names in `Implementation Steps` so coding chats jump straight to targeted reads/edits without broad exploratory greps.
- **Pre-Stage Assets First (Token Optimization):** Create and stage all (or as many as possible) assets during planning first—art, icons, audio/SFX, copy/translations, brand/store assets, and static data/config files—and list their exact paths in the plan so AG spends its token budget on code, integration, and verification.

## Build vs. Adopt (Don't Reinvent, Don't Bloat)
Before designing or building non-trivial plumbing from scratch (e.g., dialogue systems, Steamworks wrappers, localization pipelines, input remapping, packaging/CLI tools), proactively suggest a 3rd-party tool, library, framework, or addon **only when it passes all four checks**:
1. **Clear win over custom code:** Avoids substantial bespoke code or ongoing maintenance—don't pull in a dependency for a small helper.
2. **Proven & safe:** Widely adopted, actively maintained, permissively licensed (MIT/BSD/Apache), and compatible with target runtimes/platforms (Windows, Steam Deck/Linux, etc.).
3. **AI- and automation-friendly:** Uses plain-text/code-first formats (`.gd`, `.json`, `.tres`, Python) rather than opaque binary blobs or GUI-only editors, keeps a clean API footprint, and does not break headless CLI verification (`tools/run_tests.py`).
4. **Low bloat & explicit approval:** Propose the option with a brief 1–2 sentence trade-off during planning (or before writing heavy boilerplate). Never silently install dependencies or add speculative plugins to `godot-template`.

## Workflows
1. **Seed → Vertical Slice (`SEED.md`):** Read `SEED.md`, populate `brand.json`, `project.godot`, `AGENTS.md`, and `docs/ARCHITECTURE.md`, and queue Plans `001`–`004` (greybox core loop + minimal UI + tests) leading up to **Gate 1 (5-minute human playtest)**.
2. **Playtest → Polish Batch (`PLAYTEST_NOTES.md`):** Group untriaged playtest bullets by layer/risk into small numbered polish plans, queue compatible plans in `HANDOFF.md`, move backlog ideas to `plans/ROADMAP.md`, and move triaged bullets to `## Triaged Archive` with plan numbers.
3. **Build → Actionable Review & "Also Consider" Triage (`HANDOFF.md`):** When Antigravity IDE finishes an Active Batch, it rolls any out-of-scope **"Also Consider"** observations (edge cases, polish opportunities, UX tweaks, tech debt, or follow-up risks) into `## Review Notes` in [`HANDOFF.md`](HANDOFF.md) tagged `Also Consider (AG):` before setting `READY_FOR_REVIEW`. During review, the Planner **must not** merely list those notes passively—actively evaluate **every** `Also Consider (AG):` item alongside code findings, upcoming plans, and platform constraints (e.g., Steam Deck `1280x800`), recommend a concrete disposition for each—**fix now** (`NEEDS_FIX`, fold into next plan if within the `<= 6`-file cap, or queue a small polish plan), **defer** (log into a specific later plan or `plans/ROADMAP.md`), **document** (`AGENTS.md` / `docs/GODOT_GOTCHAS.md` / ADR), or **dismiss** (brief reason)—and base the recommended continuation option (presented as a clear choice menu with a custom slot) on the full picture. Clear resolved notes once triaged so `HANDOFF.md` stays under `3 KB`.

## Task Plan Template

```markdown
# Plan: <Title>

- **Status:** Draft | Ready | In Progress | Done
- **Area:** UI | Gameplay | Shader | Audio | Steam | Tooling | Docs
- **Target files:**
  - `path/to/file.gd` — `func_a()`, `func_b()`
- **Pre-staged assets (created by Planner):**
  - `assets/...` *(or `None`)*

## Goal
<1–2 sentences stating the concrete user-visible outcome.>

## Constraints & Guardrails
- Check relevant items from `AGENTS.md` (focus graph, z-index, GLSL ES, Demo Mode, save safety, player-facing copy).

## Implementation Steps
1. **<Step 1>** — exact file, function/symbol, and change.
2. **<Step 2>** — exact file, function/symbol, and change.

## Verification
- [ ] `python tools/run_tests.py` (or `--skip-import` during iteration)
- [ ] `python tools/capture_screenshots.py` (if visual/UI changed)
- [ ] Manual quick playtest check: <2–3 items>

## Ripple Effects / Docs & Marketing Sync (Required)
> Explicitly list every affected file below, or write `N/A — internal only (no player-facing change)`.
- **Code & Living Docs:** `plans/ROADMAP.md` / `docs/ARCHITECTURE.md` / `README.md` / `docs/STEAM_RELEASE_CHECKLIST.md` / `tests/run_tests.gd` / `tests/test_focus_graph.gd`
- **Store Copy, Translations & Trailer:** Store page descriptions (`<= 300` char Short Desc + BBCode), localized store copy, screenshot list, and trailer blueprint (if present in `docs/`)
- **Screenshot & Asset Auto-Gen Scripts:** `tests/capture_screenshots.gd`, `tools/capture_screenshots.py` (`EXPECTED_SHOTS`), and brand/capsule/achievement-icon generators in `tools/`
```
