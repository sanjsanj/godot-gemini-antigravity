# Architecture — `<Game Title>`

> Generated and maintained from `SEED.md`. Keep this file concise and accurate—every plan in `plans/` references it.

## 1. High-Level Overview
- **Engine:** Godot `4.8` (`gl_compatibility`, `1280×800`, `canvas_items` / `expand`)
- **Core Loop:** `<Fill from SEED.md>`
- **Primary Input:** `<Controller / Mouse / Touch>`

## 2. Directory & Scene Map
- `src/autoload/` — Global state (`GameState.gd`), input routing (`InputRouter.gd`), platform bridge (`SteamBridge.gd`), UI audio (`UiAudio.gd`).
- `src/gameplay/` — Core gameplay loop, level/session controller, visual stage.
- `src/ui/` — `Main.tscn` / `Main.gd`, menus, modals, theme/motion helpers.
- `shaders/` — Portable `gl_compatibility` shaders.
- `tests/` — Headless unit suite (`run_tests.gd`), BFS focus-graph & copy-hygiene suite (`test_focus_graph.tscn`), GPU screenshot capture (`capture_screenshots.tscn`).
- `tools/` — Python test runner, screenshot capture, procedural asset generators, and Steam build scripts.

## 3. Data & Save Schema
- **Save File:** `user://<save_filename>` (from `brand.json`), written atomically (`.tmp` + rename) with `.bak` fallback and `saved_at` timestamp for Steam Cloud conflict resolution.
- **Content Schema:** `<Document modular level/content JSON structure here>`

## 4. Key Runtime Invariants
- All reusable screens guard `_unhandled_input`, `_process`, and `queue_redraw()` with `if not visible: return`.
- All sessions reset tweens, overlays, audio, and focus in a single `_reset_runtime_state()` method.
- Demo Mode (`config/demo_mode` or export feature `"demo"`) suppresses achievements and shares the full game's Steam Cloud save file.
