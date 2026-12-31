# Godot 4.8 & Engine Gotchas

On-demand technical reference for verified engine, UI focus, shader, save, and Steam gotchas. Read only when editing the relevant subsystem (kept out of `AGENTS.md` to preserve agent token budget).

## 1. GDScript 4.8 & Headless Testing
- **Strict Type Inference on `Variant`:** Never use `:=` on untyped `Dictionary`/`Array` lookups, `wrap(...)` (returns `Variant` — use `wrapi(...)` for ints), or untyped `Node` calls. Annotate types explicitly, and pass typed `Array[T]` variables to typed `.call()` targets.
- **Headless `--script` Autoloads:** Standalone `--script` runs before `project.godot` autoload identifiers bind. Inside unit-tested autoloads, guard peer lookups with `is_inside_tree()` and `get_node_or_null("/root/...")`.
- **`XMLParser` CDATA Error:** In Godot 4.8, calling `XMLParser.get_node_data()` on `NODE_CDATA` emits `ERROR: Condition "node_type != NODE_TEXT" is true` (and malformed XML/RSS can emit engine errors). For simple XML/RSS extraction, prefer a bounded `RegEx` tag + `<![CDATA[...]]>` parser so malformed feeds never fail `run_tests.py`.
- **Sequential Windows Runs:** Run `--import`, `--script`, `test_focus_graph.tscn`, and `--quit` sequentially (never concurrently) to avoid GodotSteam DLL file locks. Always use `python tools/run_tests.py`.
- **Test Hygiene:** Reuse shared fixtures in `tests/run_tests.gd`, never add tautological `_assert_true(true)` checks, and never write to real `user://save.json` (or `brand.json` `save_filename`).

## 2. Controller-First UI & Focus Graph
- **Dynamic `Control` Sizing & Z-Order:** Always use `set_anchors_and_offsets_preset(...)` (never `set_anchors_preset(...)`) on dynamically instantiated `Control` nodes. Give popups, modals, and boot overlays explicit absolute `z_index` (`z_as_relative = false`: `>= 20` popups, `>= 40–60` modals, `>= 100` boot splashes).
- **Joypad UI Bindings:** Godot 4.8 defaults exclude Joypad A/B (`JOY_BUTTON_A`/`JOY_BUTTON_B`) from `ui_accept`/`ui_cancel`; bind both at startup in your input router.
- **No Focus Destruction:** Never `queue_free()` the currently focused button inside `focus_entered`; restyle in place. Call `remove_child(c)` before `c.queue_free()` when rebuilding grids.
- **Symmetric 4-Way Focus:** Wire explicit outgoing **and** incoming `focus_neighbor_*` links across panels separated by flexible spacers, checking parent container visibility first.
- **Invisible Screens:** Guard `_unhandled_input()`, `_process()`, and `queue_redraw()` with `if not visible: return` on reusable screens/overlays.

## 3. Rendering & Portable GLSL (`gl_compatibility`)
- **Ascending `smoothstep` & Loops:** Always pass ascending bounds `smoothstep(low, high, x)` (`1.0 - smoothstep(low, high, x)` to invert) for OpenGL ES portability. Share one `const int` between iteration loops and normalization divisors.
- **Coordinates, Cells & Seams:** Remember `FRAGCOORD.y = 0` is **top** of screen (`y` increases downward). Use `3×3` neighbor cell loops when procedural sprites can cross cell edges, and snap polar `atan` bin counts with `floor(...)` to avoid `-X` seams.

## 4. Runtime Teardown, Input, Saves & Steam
- **Shared Teardown & Timing:** Reset pause overlays, active tweens, audio/media flags, HUD state, and child focus inside `_reset_runtime_state()` on session start, finish, and exit. Keep scoring/timers delta-weighted (FPS-independent).
- **Active Joypad & Touch Cleanup:** Route `start_joy_vibration` / `stop_joy_vibration` through an active joypad ID resolver (never hardcode device `0`), and stop haptics / clear touch state on input-mode switch.
- **Save Safety & Sliders:** Write saves atomically (`.tmp` + rename), recover `.bak` via `JSON.new().parse()` (never `JSON.parse_string()`), resolve local vs. Steam Cloud via `saved_at`, sanitize loaded JSON values, and persist `HSlider` changes on `drag_ended`, `focus_exited`, and popup close.
- **Editor Steam Guard:** Keep `config/steam_enable_in_editor=false` in `project.godot` and never leave `steam_appid.txt` in the repo root (prevents Spacewar's Steam Input profile from hijacking Xbox input).
