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
- Aim for focused plans that produce small, easy-to-review commits without bundling unrelated work.
- Split large or multi-layer tasks into sequential plans or lettered subplans (`007a`, `007b`), where each chunk is independently testable and leaves the repo in a clean, passing state.
- Queue only tightly coupled sequential plans together under **Active Batch** in [`HANDOFF.md`](HANDOFF.md) (with **one verified commit per plan**, pausing early on test failure or blockers). **Never bundle unrelated tasks in one Antigravity IDE chat**—spread unrelated tasks across separate fresh AG chats to optimize token use.
- Use **Up Next (Held for Review Gate)** only when a later plan depends on an unverified architectural, schema, feel, or visual decision.
- Do not over-split small or tightly coupled changes needlessly.
- **File-Count & Sweep Discipline (Token Budget):** Keep each plan narrow in file count (`<= 5–6` target files) so execution stays concise in a fresh chat. When a mechanical change spans `>= 6` files (e.g., borderless/stylebox sweep, token rename), specify a one-shot Python transform script in the plan instead of reading and editing each file individually.
- **Exact Symbols & Anchors First:** List exact `path/to/file.gd` targets and function/symbol names in `Implementation Steps` so coding chats jump straight to targeted reads/edits without broad exploratory greps.
- **Pre-Stage Assets First (Token Optimization):** When Antigravity IDE is coding, create and stage all (or as many as possible) assets in Gemini first—art, icons, audio/SFX, copy/translations, brand/store assets, and static data/config files—and list their exact paths in the plan so AG spends its token budget on code, integration, and verification rather than generating assets.

## Build vs. Adopt (Don't Reinvent, Don't Bloat)
Before designing or building non-trivial plumbing from scratch (e.g., dialogue systems, Steamworks wrappers, localization pipelines, input remapping, packaging/CLI tools), proactively suggest a 3rd-party tool, library, framework, or addon **only when it passes all four checks**:
1. **Clear win over custom code:** Avoids substantial bespoke code or ongoing maintenance—don't pull in a dependency for a small helper.
2. **Proven & safe:** Widely adopted, actively maintained, permissively licensed (MIT/BSD/Apache), and compatible with target runtimes/platforms (Windows, Steam Deck/Linux, etc.).
3. **AI- and automation-friendly:** Uses plain-text/code-first formats (`.gd`, `.json`, `.tres`, Python) rather than opaque binary blobs or GUI-only editors, keeps a clean API footprint, and does not break headless CLI verification (`tools/run_tests.py`).
4. **Low bloat & explicit approval:** Propose the option with a brief 1–2 sentence trade-off during planning (or before writing heavy boilerplate). Never silently install dependencies or add speculative plugins to `godot-template`.

## Workflows
1. **Seed → Vertical Slice (`SEED.md`):** Read `SEED.md`, populate `brand.json`, `project.godot`, `AGENTS.md`, and `docs/ARCHITECTURE.md`, and queue Plans `001`–`004` (greybox core loop + minimal UI + tests) leading up to **Gate 1 (5-minute human playtest)**.
2. **Playtest → Polish Batch (`PLAYTEST_NOTES.md`):** Group untriaged playtest bullets by layer/risk into small numbered polish plans, queue compatible plans in `HANDOFF.md`, move backlog ideas to `plans/ROADMAP.md`, and move triaged bullets to `## Triaged Archive` with plan numbers.
3. **Build → Review & "Also Consider" Triage (`HANDOFF.md`):** When Antigravity IDE finishes an Active Batch, it rolls any out-of-scope **"Also Consider"** observations (edge cases, polish opportunities, UX tweaks, tech debt, or follow-up risks spotted during implementation) into `## Review Notes` in [`HANDOFF.md`](HANDOFF.md) tagged `Also Consider (AG):` before setting `READY_FOR_REVIEW`. During review, the Planner explicitly triages every `Also Consider (AG):` item into one of four dispositions—**fix now** (`NEEDS_FIX` or new numbered plan), **defer** (`plans/ROADMAP.md`), **document** (`AGENTS.md` / `docs/GODOT_GOTCHAS.md` / ADR), or **dismiss** (brief reason)—and clears resolved notes so `HANDOFF.md` stays under `3 KB`.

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
