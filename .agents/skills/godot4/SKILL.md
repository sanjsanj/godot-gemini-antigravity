---
name: godot4
description: >-
  Godot 4.8 commands, sharp edges, Seed-to-Plans bootstrap, and Playtest-to-Polish
  workflows for Godot games. Activate when editing GDScript, shaders, scenes, or tools.
---

# Godot 4.8 Workflow — Game Template

> **Template Protection:** If `.template_sentinel` exists (or folder is `godot-template`), **STOP** before adding any game-specific or genre-specific code, docs, or assets; redirect to `D:\Dev\<game-slug>` (see `TEMPLATE_GUIDE.md`).

## 1. Toolchain & Sequential Commands
- **Godot 4.8 Binary:** `$env:GODOT_CONSOLE_EXE`, `godot4` on `PATH`, or `godot_console_exe` in `steam/steam_config.json`.
- **Renderer:** `gl_compatibility` at `1280×800` (`canvas_items` / `expand`). Always run headless steps **sequentially** on Windows to avoid GodotSteam DLL locks:

```powershell
python tools/run_tests.py                 # Full: audit + doc budgets + import + unit + focus + boot_quit
python tools/run_tests.py --skip-import   # Fast GDScript iteration
python tools/run_tests.py --audit-only    # Static test-hygiene & doc-budget audit
python tools/capture_screenshots.py       # Windowed GPU screenshots (--preset 16x10|16x9|1080p|21x9|32x9|4x3|all)
```

## 2. Top Godot 4.8 Sharp Edges
*(Full subsystem catalog lives in `docs/GODOT_GOTCHAS.md` — read it when touching shaders, saves/sliders, or Steam.)*

1. **Strict `Variant` Typing:** Never use `:=` on untyped `Dictionary`/`Array` lookups, `wrap(...)` (use `wrapi(...)`), or untyped `Node` returns; pass typed `Array[T]` variables to typed `.call()` targets.
2. **Dynamic `Control`s & Z-Index:** Always use `set_anchors_and_offsets_preset(...)` (never `set_anchors_preset(...)`), and set explicit `z_as_relative = false` (`>=20` popups, `>=40` modals, `>=100` boot).
3. **Focus Graph:** Bind `JOY_BUTTON_A`/`B` -> `ui_accept`/`ui_cancel` at startup. Never `queue_free()` a focused button in `focus_entered`; call `remove_child(c)` before `c.queue_free()` on grid rebuilds; wire symmetric 4-way `focus_neighbor_*` checking parent visibility; guard `_unhandled_input`/`_process`/`queue_redraw` with `if not visible: return`.
4. **Headless `--script` Autoloads:** Standalone `--script` runs before autoload globals bind — guard with `is_inside_tree()` and use `get_node_or_null("/root/...")`.
5. **Portable GLSL ES:** Always pass ascending `smoothstep(low, high, x)` (`1.0 - smoothstep(...)` to invert), share one `const int` for loop bounds and normalizers, remember `FRAGCOORD.y = 0` is top of screen, and use `3×3` neighbor loops + `floor()` polar bins.
6. **Spacewar (`480`) Safety:** Keep `config/steam_enable_in_editor=false` and never leave `steam_appid.txt` in the repo root during local controller testing.

## 3. Seed-to-Plans & Playtest-to-Polish
- **Bootstrap:** `SEED.md` → sync `brand.json`, `project.godot`, `AGENTS.md`, `docs/ARCHITECTURE.md` → author Plans `001`–`004` → queue compatible plans in `plans/HANDOFF.md`.
- **Triage:** Group `PLAYTEST_NOTES.md` bullets into small `plans/<num>-<slug>.md` specs, queue in `plans/HANDOFF.md`, park long-term ideas in `plans/ROADMAP.md`, and archive triaged notes to `## Triaged Archive`.
- **Review & "Also Consider" Loop:** On batch completion, roll AG's out-of-scope **"Also Consider"** observations into `plans/HANDOFF.md` → `## Review Notes` (`Also Consider (AG): ...`) before `READY_FOR_REVIEW`. During review, the Planner triages every item (`NEEDS_FIX`/new plan, `plans/ROADMAP.md`, docs/gotchas, or dismiss) and clears resolved notes.

## 4. Token-Light Execution
- **Mechanical Multi-File Sweeps:** For repetitive edits across `>= 6` files (stylebox/token sweeps, bulk renames), run a short verified Python script in 1 command instead of reading/editing files one by one.
- **Bounded Discovery & Search:** Delegate broad discovery to a `research` subagent returning `path:line` pointers only. Never pipe PowerShell `Select-String` into `Format-Table -Wrap`; emit compact `path:line: text` capped with `Select-Object -First 40`.
- **Subagent Screenshot QA:** Inspect only changed `builds/screenshots/` via a disposable subagent (`medium` res unless debugging a flaw) so PNGs stay out of main chat context.
