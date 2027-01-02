# Template Guide — What `godot-template` Is & How to Evolve It

> **Who this is for:** Any developer or AI agent opening `godot-template` from zero—either to understand how the seed-to-ship workflow operates, or to improve and expand the template itself.

## 1. What This Repository Is (and Is Not)

`godot-template` is a **reusable Godot 4.8 seed-to-ship starter repository** distilled from building and shipping a complete Steam game from initial prototype to release. Its purpose is to let every new game start with production-grade guardrails, headless testing, controller verification, GPU screenshot capture, and a decoupled AI planning/execution workflow already wired in—so human effort stays focused on **game feel, creative direction, and release sign-off** instead of rebuilding plumbing.

- **It IS:** A genre-agnostic, controller-first, Steam-ready Godot 4.8 foundation (`gl_compatibility`, `1280×800` `canvas_items`/`expand` for Steam Deck 16:10 + ultrawide `21:9`/`32:9`) that works for new games, retrofits cleanly into existing Godot 4 projects (see `README.md` Track C), and plugs into Antigravity IDE, Antigravity CLI (`agy`), Claude Code, Cursor, Codex, Copilot, or Godot MCP setups.
- **It is NOT:** A place to build a specific game. Always copy/clone it into a fresh repo (`<game-slug>`), delete `.template_sentinel`, and run `git init -b main` (or use GitHub's **"Use this template"** button) before customizing `SEED.md` or `brand.json`.

## 2. The Seed-to-Ship Workflow Architecture

Every file in this template maps to a specific stage in a repeatable 5-phase lifecycle governed by **4 human gates**:

| File / Folder | Role in the System | Why It Exists |
| :--- | :--- | :--- |
| `SEED.md` | 1-page game input contract | Turns a raw idea into a structured spec that bootstraps `brand.json`, `project.godot`, `AGENTS.md`, `docs/ARCHITECTURE.md`, and vertical-slice Plans `001`–`004`. |
| `brand.json` | Single source of truth for identity | Drives title, palette, save filename, and Steam AppIDs across scripts and tests without hardcoded strings. |
| `AGENTS.md` + `.agents/skills/godot4/SKILL.md` + `.github/copilot-instructions.md` | Persistent engineering memory | Encodes hard-won Godot 4.8, controller focus, GLSL ES, save-safety, and Windows headless sequencing gotchas so AI agents never repeat solved bugs. |
| `plans/` (`README.md`, `HANDOFF.md`, `ROADMAP.md`) | Decoupled Planner ↔ Builder queue & roadmap | Splits work into small, independently testable plans executed sequentially with **one verified commit per plan** and explicit review gates, rolls AG's **"Also Consider"** follow-ups into `HANDOFF.md` `Review Notes` for Planner triage during review, tracks prioritized roadmap & backlog (with `## Done` hygiene), and pre-stages assets in Gemini before handoff to optimize coding-agent token use. |
| `PLAYTEST_NOTES.md` | Raw human feedback scratchpad | Lets you play for 20 minutes, dump raw bullets, and have the Planner triage them into numbered polish plans and archive completed notes cleanly. |
| `tests/run_tests.gd` + `tests/test_focus_graph.gd` + `tools/run_tests.py` | Automated verification gate | Runs Godot sequentially on Windows, fails loudly on any `SCRIPT ERROR:` / `ERROR:` (even on exit `0`), audits test hygiene, checks BFS D-pad reachability, and blocks raw developer paths in player-facing UI. |
| `tests/capture_screenshots.gd` + `tools/capture_screenshots.py` | Automated visual QA & store shots | Renders real windowed GPU screenshots across `16:10`, `16:9`, `1080p`, `21:9`, `32:9`, and `4:3` presets to catch layout clipping and produce Steam store assets. |
| `tools/build_brand_assets.py` | Programmatic v1 brand assets | Generates vector/math brand assets from `brand.json` with zero pre-generated AI art (avoiding Steam's Pre-Generated AI disclosure). |
| `docs/` (`ARCHITECTURE.md`, `STEAM_RELEASE_CHECKLIST.md`) | Living documentation | Keeps architecture and Steam launch requirements synchronized with the code. |
| `.template_sentinel` | In-place edit guard | Signals to AI agents and `tools/run_tests.py` that this folder is the live template, blocking accidental game-specific edits. |
| `.template_version.json` + `tools/check_template_update.py` | Weekly upstream update nudge | Tracks `synced_commit` and non-blockingly nudges template-derived projects once every 7 days when upstream template commits land (`--changelog`, `--mark-synced`, `--snooze`). Auto-skips when `.template_sentinel` exists. |

### The 4 Human Gates
1. **Gate 1 — Vertical Slice (5 min):** Play the greybox core loop (`Plans 001–004`). Confirm the core mechanic feels good before investing in content or polish.
2. **Gate 2 — Aesthetic & Audio Lock (15 min):** Choose the winning palette, typography, and audio vibe; then scale content modularly/procedurally.
3. **Gate 3 — Pre-Beta Playtest (20–30 min):** Play end-to-end on target hardware (ultrawide + controller / Steam Deck) and dump friction into `PLAYTEST_NOTES.md`.
4. **Gate 4 — Steamworks & Legal Sign-Off:** Swap Spacewar `480` for real AppIDs, verify `docs/STEAM_RELEASE_CHECKLIST.md`, and publish.

## 3. How to Improve & Expand This Template

Anyone (human or AI) can evolve `godot-template` safely by following five rules:

1. **Keep It Strictly Universal (Warn & Redirect Otherwise):** Only add code, tests, scripts, docs, or rules that are relevant to **all** projects that could use this template (e.g., input routing, atomic save/Steam Cloud helpers, UI focus/motion utilities, SteamPipe build automation, CI/orchestrator scripts). If a proposed addition is specific to one game or genre (bespoke mechanics, genre-only shaders/audio, game-specific UI/lore/levels), **stop, warn the user, and put it in that project's own repository** instead.
2. **Backport Real-World Learnings:** Whenever a shipped or in-progress game uncovers a non-obvious Godot 4.8 bug, controller focus edge case, shader portability trap, or Steam export requirement, strip game-specific names and backport the rule/check into `AGENTS.md`, `.agents/skills/godot4/SKILL.md`, `tests/`, or `tools/`.
3. **Preserve the Zero-Friction Baseline:** After any template change, `godot-template` must still:
   - Keep `.template_sentinel` present and `brand.json` at its neutral placeholder (`Untitled Game` / `untitled-game`).
   - Boot cleanly (`--quit`) with zero `SCRIPT ERROR:` or `ERROR:` lines.
   - Pass `python tools/run_tests.py` and `python tools/capture_screenshots.py` out of the box with zero manual setup beyond a Godot 4.8 binary.
4. **Document New Capabilities:** Update `README.md`, `TEMPLATE_GUIDE.md` (table above), and `AGENTS.md` whenever you add a new script, autoload module, or workflow step so the next person or AI starts with full context.
5. **Offer to Cascade Changes Downstream:** Whenever `godot-template` is updated (rules, tests, tooling, workflows, or starter modules), ask the user whether they want to cascade those changes into other existing project folders based on this template, and confirm which projects to update before editing them.

## 4. High-Value Extension Roadmap (Ideas for Future Contributors)

- **Reusable `src/autoload/` Core Modules:** Add optional, tested starter autoloads for `InputRouter.gd` (gamepad/mouse/touch switching + `JOY_BUTTON_A`/`B` UI bindings + active joypad vibration routing), `SaveManager.gd` (atomic `.tmp` + `.bak` + `saved_at` Steam Cloud merge), and `SteamBridge.gd` (Demo Mode achievement suppression + store CTA).
- **Generic `tools/build_steam.py`:** Parameterize SteamPipe VDF generation, Demo asset trimming, PCK size/exclusion auditing, and `--ship-check` from `brand.json` + `steam/steam_config.json`.
- **Autonomous Local Orchestrator (Step 3):** Add a local script that reads `plans/HANDOFF.md`, invokes a coding agent per plan, runs `tools/run_tests.py` (with bounded self-heal retries) and `tools/capture_screenshots.py` (with vision QA), commits each passing plan, and pauses only at **Held for Review Gate**.
- **Template Cloner Script (`tools/new_game.py`):** A 1-command helper (`python tools/new_game.py --slug my-game --title "My Game"`) that copies `godot-template` into a new sibling folder (`../my-game`), strips `.git` and `.template_sentinel`, seeds `brand.json` and `project.godot`, and initializes a fresh git repository automatically.
