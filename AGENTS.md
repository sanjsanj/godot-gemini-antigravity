---
description: Universal Godot 4.8, controller-first, testing, Steam, and planning guardrails.
---

# `<Game Title>` — Project Rules

## Template Protection (READ FIRST)
- If `.template_sentinel` exists (or folder is `godot-template`), this is the **template**—not a game. **STOP**; redirect game edits (`SEED.md`, `brand.json`, `project.godot`, `plans/`, genre code/assets) to a clone (`<game-slug>`, no `.git`/`.template_sentinel`). Generic edits only (`TEMPLATE_GUIDE.md`); delete `.template_sentinel` + this block on bootstrap.
- **Cascade Check:** After editing `godot-template`, ask which template-based projects should get the update.

## Design Invariants
> Populate from `SEED.md` on bootstrap (hard regression boundaries).
- **Core Loop & Input:** `<Primary input modes, controller bindings, mouse/touch rules from SEED.md>`
- **Difficulty / Progression:** `<Modes, tiers, unlock rules, scoring invariants>`
- **Demo & Shared Cloud:** Opt-in via `"demo": true`; locked content opens Steam CTA; suppress achievements in state & `SteamBridge`; Demo shares `brand.json`'s `save_filename`.

## Non-Negotiable Guardrails
- **UI & Focus:** `set_anchors_and_offsets_preset(...)` on dynamic `Control`s, `z_as_relative = false` (`>=20` popups, `>=40` modals, `>=100` boot), never `queue_free()` focused buttons in `focus_entered`, symmetric 4-way `focus_neighbor_*`, `>= 12px` Deck font floor, `if not visible: return` in `_unhandled_input`/`_process`/`queue_redraw`.
- **Runtime & Saves:** Reset state/tweens/overlays in `_reset_runtime_state()`, delta-weight timers/scoring, route haptics via active joypad resolver, atomic saves (`.tmp`+rename), hide raw paths/extensions (`res://`, `.json`, `.gdshader`, `.ogg`) in UI.
- **Deep Gotchas:** Read `docs/GODOT_GOTCHAS.md` before shaders, headless tests, touch scroll, localization, saves/sliders, or Steam exports.

## Verification & Git
- **Tests:** Run `python tools/run_tests.py` (sequential Windows runs; fails on `ERROR:`/`SCRIPT ERROR:`, bloat, plan sizing, doc budgets).
- **Visuals:** After UI edits, run `python tools/capture_screenshots.py`, inspect changed `builds/screenshots/` via subagent (`medium` res; no PNGs in main chat), add 2–3 **Quick playtest check** bullets.
- **Release Hygiene:** Run `python tools/build_release.py --check-only` before export.
- **Commit & Push:** Stage relevant files only (never `steam_appid.txt`, `export_credentials.cfg`, `*.tmp`, `builds/`, `raw_videos/`, `steam/generated/`, `~*.dll`), commit, bare `git push` (retry `BypassSandbox: true` if blocked).

## Workflow & Token Hygiene
- **Sequential Handoff (`plans/`):** Strictly sequential turns (no tandem runs) and **1 active plan/chat**. On **"go"** (`READY_FOR_AG`/`NEEDS_FIX`), set `IN_PROGRESS`, implement Active Batch + tests + screenshots + listed doc syncs, rotate to `HISTORY.md`, log `Also Consider (AG):`, set `READY_FOR_REVIEW`, commit & push. On review, Planner triages `Also Consider (AG):` notes and archives approved plans to `plans/completed/`.
- **Living Docs:** Sync `ROADMAP.md`, `ARCHITECTURE.md`, `README.md`, `STEAM_*`, and screenshot scripts when behavior changes. Move done items to `## Done`/`## Triaged Archive`.
- **Adopt & Budgets:** MIT/BSD/Apache, AI-friendly libs (`plans/README.md`); no unapproved deps. Gotchas -> `docs/GODOT_GOTCHAS.md`. Caps: `AGENTS<=4KB`, `HANDOFF<=3KB`, `SKILL<=4.5KB`, `copilot<=1.5KB`, `plans<=5.5KB` & `<=6` files.
- **Ripple Effects:** Check saves, achievements, Demo/Full, focus, Deck, `reduce_motion`, and living docs/store copy.

## On-Demand Docs
`docs/ARCHITECTURE.md` · `docs/GODOT_GOTCHAS.md` · `plans/ROADMAP.md` · `TEMPLATE_GUIDE.md` · `SEED.md`
