---
description: Universal Godot 4.8, controller-first, testing, Steam, and planning guardrails.
---

# `<Game Title>` — Project Rules

## Template Protection (READ FIRST)
- If `.template_sentinel` exists (or folder is `godot-template`), this is the **template**—not a game. **STOP** and redirect game-specific edits (`SEED.md`, `brand.json`, `project.godot`, `plans/`, genre code/assets) to a new cloned repo (`<game-slug>`, without `.git`/`.template_sentinel`). Only generic updates belong here (`TEMPLATE_GUIDE.md`). Delete `.template_sentinel` + this section on bootstrap.
- **Cascade Check:** After editing `godot-template`, ask which template-based project folders should receive the changes.

## Design Invariants
> Populate from `SEED.md` on bootstrap (hard regression boundaries).
- **Core Loop & Input:** `<Primary input modes, controller bindings, mouse/touch rules from SEED.md>`
- **Difficulty / Progression:** `<Modes, tiers, unlock rules, scoring invariants>`
- **Demo & Shared Cloud:** Content opts in via `"demo": true`; locked content opens Steam CTA; achievements stay suppressed in state logic & `SteamBridge`; Demo shares `brand.json`'s `save_filename`.

## Non-Negotiable Guardrails
- **UI & Focus:** Use `set_anchors_and_offsets_preset(...)` on dynamic `Control`s, explicit `z_as_relative = false` (`>=20` popups, `>=40` modals, `>=100` boot), never `queue_free()` a focused button in `focus_entered`, wire symmetric 4-way `focus_neighbor_*`, and guard `_unhandled_input`/`_process`/`queue_redraw` with `if not visible: return`.
- **Runtime & Saves:** Reset session state/tweens/overlays in `_reset_runtime_state()`, keep timers/scoring delta-weighted, route haptics via an active joypad ID resolver, write saves atomically (`.tmp` + rename), and never show raw paths/extensions (`res://`, `.json`, `.gdshader`, `.ogg`) in player UI.
- **Deep Gotchas:** Read `docs/GODOT_GOTCHAS.md` before editing shaders, headless tests, saves/sliders, or Steam exports.

## Verification & Git
- **Tests:** Run `python tools/run_tests.py` (sequential Windows runs; fails on `ERROR:`/`SCRIPT ERROR:`, test bloat, or doc byte-budget overflow).
- **Visuals:** After UI/visual edits, run `python tools/capture_screenshots.py`, inspect `builds/screenshots/`, and include a 2–3 bullet **Quick playtest check**.
- **Clean Commits:** Stage only relevant files (never `steam_appid.txt`, `*.tmp`, `builds/`, `raw_videos/`, `steam/generated/`, `~*.dll`).

## Workflow & Token Hygiene
- **Bootstrap & Handoff (`plans/`):** Bootstrap `SEED.md` → `docs/ARCHITECTURE.md` + vertical-slice plans; triage `PLAYTEST_NOTES.md` into `plans/<num>-<slug>.md`. On **"go"**/**"next plan"**, read `plans/HANDOFF.md`; if `READY_FOR_AG`/`NEEDS_FIX`, set `IN_PROGRESS`, run Active Batch sequentially (1 commit/plan), keep latest summary (rotate older to `plans/HISTORY.md`), set `READY_FOR_REVIEW`, and commit. Move approved plans to `plans/completed/`.
- **Docs & Marketing Sync:** Sync `docs/RELEASE_TODO.md`, `docs/ARCHITECTURE.md`, `README.md`, `docs/STEAM_RELEASE_CHECKLIST.md`, and screenshot/asset scripts in plan scope on player-facing changes; open `docs/STEAM_STORE_*` only when store copy changes. Move done items to `## Done` / `## Triaged Archive`.
- **Build vs. Adopt:** Before building non-trivial plumbing from scratch, suggest a proven, safe, AI-friendly (text-first, headless-safe, low-bloat) 3rd-party tool/lib if clearly better (`plans/README.md`); never add deps unapproved.
- **Budgets:** Deep gotchas → `docs/GODOT_GOTCHAS.md` (no duplication). Hard budgets (`tools/run_tests.py`): `AGENTS.md <= 4 KB`, `plans/HANDOFF.md <= 3 KB`, `.agents/skills/godot4/SKILL.md <= 4.5 KB`, `.github/copilot-instructions.md <= 1.5 KB`.
- **Ripple Effects:** Check second-order impacts (saves, achievements, Demo/Full, focus, ultrawide/Deck, `reduce_motion`, docs/store).

## On-Demand Docs
`docs/ARCHITECTURE.md` · `docs/GODOT_GOTCHAS.md` · `TEMPLATE_GUIDE.md` · `SEED.md`
