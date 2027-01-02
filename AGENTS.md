---
description: Universal Godot 4.8, controller-first, testing, Steam, and planning guardrails.
---

# `<Game Title>` — Project Rules

## Template Protection (READ FIRST)
- If `.template_sentinel` exists (or folder is `godot-template`), this is the **template**—not a game. **STOP**; redirect game edits (`SEED.md`, `brand.json`, `project.godot`, `plans/`, genre code/assets) to a clone (`<game-slug>`, no `.git`/`.template_sentinel`). Generic edits only (`TEMPLATE_GUIDE.md`); delete `.template_sentinel` + this block on bootstrap.
- **Cascade Check:** After editing `godot-template`, ask which template-based projects should receive the changes.

## Design Invariants
> Populate from `SEED.md` on bootstrap (hard regression boundaries).
- **Core Loop & Input:** `<Primary input modes, controller bindings, mouse/touch rules from SEED.md>`
- **Difficulty / Progression:** `<Modes, tiers, unlock rules, scoring invariants>`
- **Demo & Shared Cloud:** Content opts in via `"demo": true`; locked content opens Steam CTA; suppress achievements in state & `SteamBridge`; Demo shares `brand.json`'s `save_filename`.

## Non-Negotiable Guardrails
- **UI & Focus:** Use `set_anchors_and_offsets_preset(...)` on dynamic `Control`s, `z_as_relative = false` (`>=20` popups, `>=40` modals, `>=100` boot), never `queue_free()` focused buttons in `focus_entered`, symmetric 4-way `focus_neighbor_*`, and `if not visible: return` in `_unhandled_input`/`_process`/`queue_redraw`.
- **Runtime & Saves:** Reset state/tweens/overlays in `_reset_runtime_state()`, delta-weight timers/scoring, route haptics via active joypad resolver, write saves atomically (`.tmp`+rename), and hide raw paths/extensions (`res://`, `.json`, `.gdshader`, `.ogg`) in UI.
- **Deep Gotchas:** Read `docs/GODOT_GOTCHAS.md` before shaders, headless tests, saves/sliders, or Steam exports.

## Verification & Git
- **Tests:** Run `python tools/run_tests.py` (sequential Windows runs; fails on `ERROR:`/`SCRIPT ERROR:`, bloat, or doc budgets).
- **Visuals:** After UI/visual edits, run `python tools/capture_screenshots.py`, inspect changed `builds/screenshots/` via subagent (`medium` res; no PNGs in main chat), add 2–3 **Quick playtest check** bullets.
- **Commit & Push:** Stage relevant files only (never `steam_appid.txt`, `export_credentials.cfg`, `*.tmp`, `builds/`, `raw_videos/`, `steam/generated/`, `~*.dll`), commit cleanly, then run bare `git push` alone (retry `BypassSandbox: true` if blocked).

## Workflow & Token Hygiene
- **Bootstrap & Handoff (`plans/`):** Bootstrap `SEED.md` -> `docs/ARCHITECTURE.md` + slice plans; triage `PLAYTEST_NOTES.md` -> `plans/<num>-<slug>.md`. Queue **1 plan/AG chat** (hold `0XXb` in Up Next). On **"go"**/**"next plan"** (`READY_FOR_AG`/`NEEDS_FIX`), set `IN_PROGRESS`, run Active Batch (1 commit/plan), rotate old summaries to `HISTORY.md`, roll **"Also Consider"** into `Review Notes` (`Also Consider (AG):`), set `READY_FOR_REVIEW`, commit, push. On review, Planner triages every `Review Notes` item vs. upcoming plans before recommending next steps, clears resolved notes, and archives to `plans/completed/`.
- **Docs & Marketing Sync:** Sync `plans/ROADMAP.md`, `docs/ARCHITECTURE.md`, `README.md`, `docs/STEAM_RELEASE_CHECKLIST.md`, and screenshot/asset scripts on player-facing edits; open `docs/STEAM_STORE_*` only if copy changes. Move done items to `## Done`/`## Triaged Archive`.
- **Build vs. Adopt:** Before custom plumbing, suggest proven MIT/BSD/Apache, text-first, headless-safe 3rd-party libs (`plans/README.md`); never add deps unapproved.
- **Budgets:** Deep gotchas -> `docs/GODOT_GOTCHAS.md` (no dupes). Caps (`tools/run_tests.py`): `AGENTS.md<=4KB`, `HANDOFF.md<=3KB`, `SKILL.md<=4.5KB`, `copilot-instructions.md<=1.5KB`, `plans/*.md<=5.5KB` & `<=6` `Target files` (`0XXa`/`0XXb`).
- **Ripple Effects:** Check saves, achievements, Demo/Full, focus, ultrawide/Deck, `reduce_motion`, docs/store.

## On-Demand Docs
`docs/ARCHITECTURE.md` · `docs/GODOT_GOTCHAS.md` · `plans/ROADMAP.md` · `TEMPLATE_GUIDE.md` · `SEED.md`
