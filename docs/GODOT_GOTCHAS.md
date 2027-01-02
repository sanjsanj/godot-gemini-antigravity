# Godot 4.8 & Engine Gotchas

On-demand technical reference for verified engine, UI focus, shader, save, localization, and Steam gotchas. Read only when editing the relevant subsystem (kept out of `AGENTS.md` to preserve agent token budget).

## 1. GDScript 4.8 & Headless Testing
- **Strict Type Inference on `Variant`:** Never use `:=` on untyped `Dictionary`/`Array` lookups, `wrap(...)` (returns `Variant` — use `wrapi(...)` for ints), or untyped `Node` calls. Annotate types explicitly, and pass typed `Array[T]` variables to typed `.call()` targets.
- **Headless `--script` Autoloads:** Standalone `--script` runs before `project.godot` autoload identifiers bind. Inside unit-tested autoloads, guard peer lookups with `is_inside_tree()` and `get_node_or_null("/root/...")`.
- **`XMLParser` CDATA Error:** In Godot 4.8, calling `XMLParser.get_node_data()` on `NODE_CDATA` emits `ERROR: Condition "node_type != NODE_TEXT" is true` (and malformed XML/RSS can emit engine errors). For simple XML/RSS extraction, prefer a bounded `RegEx` tag + `<![CDATA[...]]>` parser so malformed feeds never fail `run_tests.py`.
- **Sequential Windows Runs:** Run `--import`, `--script`, `test_focus_graph.tscn`, and `--quit` sequentially (never concurrently) to avoid GodotSteam DLL file locks. Always use `python tools/run_tests.py`.
- **Test Hygiene & Modular Suites:** Reuse shared fixtures and split growing suites into `tests/suites/*.gd` `RefCounted` modules (~200–450 lines each). Never add tautological `_assert_true(true)` checks, and never write to real `user://save.json` (or `brand.json` `save_filename`).
- **Stale `Object` Casts in Shared Test Contexts:** In multi-phase `RefCounted` suites sharing a `ctx: Dictionary`, never cast an `Object`/`RefCounted` back out of `ctx` after an earlier phase freed or replaced it — Godot raises `SCRIPT ERROR: Trying to cast a freed object.`

## 2. Controller-First UI, Steam Deck & Focus Graph
- **Dynamic `Control` Sizing & Z-Order:** Always use `set_anchors_and_offsets_preset(...)` (never `set_anchors_preset(...)`) on dynamically instantiated `Control` nodes. Give popups, modals, and boot overlays explicit absolute `z_index` (`z_as_relative = false`: `>= 20` popups, `>= 40–60` modals, `>= 100` boot splashes).
- **Joypad & Steam Deck Bindings:** Godot 4.8 defaults exclude Joypad A/B (`JOY_BUTTON_A`/`JOY_BUTTON_B`) from `ui_accept`/`ui_cancel`; bind both at startup in your input router, alongside `JOY_BUTTON_RIGHT_STICK` (trackpad click), `JOY_BUTTON_START` (Options), `InputEventPanGesture` (trackpad scroll), and a Right Stick scroll fallback for overflowing `ScrollContainer`s.
- **No Focus Destruction:** Never `queue_free()` the currently focused button inside `focus_entered`; restyle in place. Call `remove_child(c)` before `c.queue_free()` when rebuilding grids.
- **Symmetric 4-Way Focus:** Wire explicit outgoing **and** incoming `focus_neighbor_*` links across panels separated by flexible spacers, checking parent container visibility first.
- **Invisible Screens:** Guard `_unhandled_input()`, `_process()`, and `queue_redraw()` with `if not visible: return` on reusable screens/overlays.
- **Overlay Sync (`sort_children` vs `resized`):** Overlay pills or highlights tracking `HBoxContainer` children with `SIZE_EXPAND_FILL` must connect `Container.sort_children` rather than `Control.resized`; `resized` fires before `NOTIFICATION_SORT_CHILDREN` expands child widths, leaving overlays squished on first render.
- **Touchscreen `ScrollContainer` Drag-Scroll:** Child `Button`/`PanelContainer`/`Control` nodes default to `MOUSE_FILTER_STOP`, which consumes `InputEventScreenDrag` so touch-scrolling only works in empty space. Always set `scroll_deadzone >= 12` and flip `MOUSE_FILTER_STOP` descendants to `MOUSE_FILTER_PASS` (preserving `MOUSE_FILTER_IGNORE` overlays and `ScrollBar`s).
- **Boot Splash Must Be PNG (`boot_splash/image`):** Godot 4.8 only loads `.png` for `[application] boot_splash/image` (pointing to `.svg` fails `--import` and boot with `The only supported format is PNG`). Rasterize to `.png` and set `boot_splash/fullsize=false` so square icons center cleanly without stretching.
- **`HBoxContainer` `OVERRUN_TRIM_ELLIPSIS` Collapse:** A `Label` with `text_overrun_behavior = OVERRUN_TRIM_ELLIPSIS` placed beside a `SIZE_EXPAND_FILL` sibling collapses to `0px` unless given `SIZE_EXPAND_FILL` or `SIZE_SHRINK_END` without ellipsis trimming.
- **Steam Deck Font Floor (`>= 12px`):** Keep all player-facing UI text at or above `12px` so labels remain legible on 7.0" LCD and 7.4" OLED screens at `1280x800`.

## 3. Rendering & Portable GLSL (`gl_compatibility`)
- **Ascending `smoothstep` & Loops:** Always pass ascending bounds `smoothstep(low, high, x)` (`1.0 - smoothstep(low, high, x)` to invert) for OpenGL ES portability. Share one `const int` between iteration loops and normalization divisors.
- **Coordinates, Cells & Seams:** Remember `FRAGCOORD.y = 0` is **top** of screen (`y` increases downward). Use `3×3` neighbor cell loops when procedural sprites can cross cell edges, and snap polar `atan` bin counts with `floor(...)` to avoid `-X` seams.

## 4. Runtime Teardown, Input, Saves, i18n & Steam
- **Shared Teardown & Timing:** Reset pause overlays, active tweens, audio/media flags, HUD state, and child focus inside `_reset_runtime_state()` on session start, finish, and exit. Keep scoring/timers delta-weighted (FPS-independent).
- **Active Joypad & Touch Cleanup:** Route `start_joy_vibration` / `stop_joy_vibration` through an active joypad ID resolver (never hardcode device `0`), and stop haptics / clear touch state on input-mode switch.
- **Save Safety & Sliders:** Write saves atomically (`.tmp` + rename), recover `.bak` via `JSON.new().parse()` (never `JSON.parse_string()`), resolve local vs. Steam Cloud via `saved_at`, sanitize loaded JSON values, and persist `HSlider` changes on `drag_ended`, `focus_exited`, and popup close.
- **Zero-Bloat CJK/Cyrillic Localization:** Use Godot's `TranslationServer` CSV pipeline (gitignore compiled `*.translation` files) and attach a `SystemFont` fallback chain (`Noto Sans CJK SC`, `Noto Sans CJK JP`, `Noto Sans CJK KR`, `Microsoft YaHei UI`, `Yu Gothic UI`, `Malgun Gothic`, `Segoe UI`, `Noto Sans`) to your theme font so CJK/Cyrillic glyphs render cleanly on Windows and SteamOS without bundling multi-MB font binaries.
- **Editor Steam Guard:** Keep `config/steam_enable_in_editor=false` in `project.godot` and never leave `steam_appid.txt` in the repo root (prevents Spacewar's Steam Input profile from hijacking Xbox input).
