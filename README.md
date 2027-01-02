# Godot 4.8 AI Game Factory (`godot-gemini-antigravity`)

**Go from a 1-page game idea to a tested, controller-ready, Steam-ready Godot 4.8 game—without fighting AI hallucinations, broken UI focus, or bloated token bills.**

This template pairs a **Gemini (Planner) ↔ Antigravity IDE (Builder)** workflow with automated Godot 4.8 guardrails, headless verification, controller focus-graph testing, and multi-aspect GPU screenshot capture.

Whether you're a **non-technical creator** who wants an AI partner to guide you step by step, or an **indie developer** tired of babysitting AI coding sessions, this repository gives every new game a production-grade foundation out of the box.

---

## Why This Workflow Works

Most AI-assisted game projects stall after the prototype: prompts get huge, silent GDScript errors pile up, controller navigation breaks, and layout bugs slip through. This template solves that by separating **creative planning** from **disciplined code execution**:

```mermaid
flowchart LR
    A["1. SEED.md (1-page idea)"] --> B["2. Gemini (Planner & Asset Pre-Stager)"]
    B --> C["plans/HANDOFF.md (Small numbered plans)"]
    C --> D["3. Antigravity IDE (Builder: type 'go')"]
    D --> E["Automated Tests & GPU Screenshots"]
    E --> F["4. Human Playtest (5-15 min)"]
    F --> G["PLAYTEST_NOTES.md"]
    G --> B
```

- **For non-techies & solo creatives:** You stay in the director's chair. Describe your game in plain English (`SEED.md`), let Gemini design the architecture and pre-stage assets, type **`go`** in Antigravity IDE, and playtest every 5–15 minutes.
- **For techies & indie devs:** Built-in engineering guardrails keep AI coding fast and reliable:
  - **Token-budgeted agent docs:** Automated byte limits on `AGENTS.md` and `plans/HANDOFF.md` prevent context bloat.
  - **Loud headless testing:** `tools/run_tests.py` runs Godot sequentially and fails on *any* `SCRIPT ERROR:` or `ERROR:` (even if Godot exits `0`).
  - **Controller-first verification:** Automated BFS focus-graph checks (`tests/test_focus_graph.gd`) verify D-pad/stick reachability and block raw developer strings from leaking into UI.
  - **Visual QA across aspect ratios:** `tools/capture_screenshots.py` captures real GPU screenshots for Steam Deck `16:10`, `16:9`, `1080p`, and ultrawide `21:9` / `32:9`.
  - **Programmatic starter branding:** `tools/build_brand_assets.py` generates clean v1 icons and capsules from `brand.json`.

> **Note:** Tuned for **Gemini + Antigravity IDE**, but `AGENTS.md` and `.github/copilot-instructions.md` keep the core guardrails compatible with other AI coding assistants too.

---

## Prerequisites (5-Minute Setup)

Before you start, install these free tools:

1. **[Godot 4.8](https://godotengine.org/download/)** — Standard (GDScript) edition. *(On Windows, keep the included `*_console.exe` binary next to the main executable for automated testing.)*
2. **[Python 3.10+](https://www.python.org/downloads/)** — Runs the automated test, screenshot, and brand-asset scripts. *(On Windows, check **"Add Python to PATH"** during install.)*
3. **[Gemini](https://gemini.google.com/)** — Acts as your game designer, architect, playtest triager, and asset pre-stager.
4. **[Antigravity IDE](https://antigravity.google/)** — Acts as your coding agent, implementing one verified plan per commit.
5. **[Git](https://git-scm.com/downloads)** *(optional for Track A, recommended for Track B)* — Tracks every verified change so you can always roll back cleanly.

---

## Quickstart — Choose Your Track

### Track A: Guided Start (Non-Techies & First-Timers)

No command-line experience required—let the AI walk you through everything.

1. **Create your own copy of this template:**
   - Click the green **"Use this template"** button on GitHub → **"Create a new repository"**, then clone or download it to your computer.
   - *(Or click **Code → Download ZIP** and unzip it into a new folder named after your game.)*
2. **Kick off with the onboarding prompt:**
   Open your new game folder in **Gemini** (or **Antigravity IDE**) and paste:
   > *"Explain how to use this repo to me, then interview me to fill out `SEED.md` and walk me through building my first playable vertical slice."*
3. **Let Gemini set up your project:**
   Gemini will ask a few plain-English questions about your game idea, fill out `SEED.md`, remove `.template_sentinel`, update `brand.json` and `project.godot`, and queue your first 4 build plans in `plans/HANDOFF.md`.
4. **Build in Antigravity IDE:**
   Open the same folder in **Antigravity IDE** and simply type:
   > **`go`**
   Antigravity will build the plans one by one, run the automated tests, capture screenshots, and pause when your vertical slice is ready.
5. **Playtest & iterate:**
   Play your game for 5 minutes! Jot rough thoughts into [`PLAYTEST_NOTES.md`](PLAYTEST_NOTES.md) and tell Gemini:
   > *"Triage `PLAYTEST_NOTES.md` into numbered polish plans and queue them in `plans/HANDOFF.md`."*

---

### Track B: Fast Start (Techies & CLI)

1. **Create a new repo** via GitHub's **"Use this template"** button—or clone manually into a fresh folder, delete `.template_sentinel`, and re-initialize git:
   ```bash
   git clone https://github.com/sanjsanj/godot-gemini-antigravity my-new-game
   cd my-new-game
   rm -rf .git .template_sentinel
   git init -b main
   ```
   *(Do **not** build a game directly inside the template folder itself.)*
2. **Verify your Godot 4.8 + Python setup:**
   `tools/godot_env.py` auto-detects `godot4`/`godot` on `PATH` and common install folders, or you can set `GODOT_CONSOLE_EXE` (or `godot_console_exe` in `steam/steam_config.json`).
   ```bash
   python tools/run_tests.py
   python tools/capture_screenshots.py
   ```
3. **Fill out [`SEED.md`](SEED.md)** (10 minutes) with your core loop, controls, pillars, palette, and v1 scope.
4. **Bootstrap in Gemini:**
   > *"Read `SEED.md`, update `brand.json`, `project.godot`, `AGENTS.md`, and `docs/ARCHITECTURE.md`, and queue the vertical-slice plans (`001`–`004`) in `plans/HANDOFF.md`."*
5. **Build in Antigravity IDE:** Type **`go`** to execute the Active Batch sequentially (one verified commit per plan).
6. **Playtest → Polish Loop:** Dump playtest notes into [`PLAYTEST_NOTES.md`](PLAYTEST_NOTES.md) and ask Gemini to triage them into the next batch in `plans/HANDOFF.md`.

---

### Track C: Adopting into an Existing Game

Already have a Godot 4 project in progress? You don't need to start over or restructure your folders—the workflow, guardrails, and test runners drop in alongside your existing code:

1. **Copy only the scaffolding into your repo root:**
   - **Copy:** `AGENTS.md`, `.agents/`, `.github/`, `plans/`, `docs/`, `tools/`, `tests/`, `brand.json`, `PLAYTEST_NOTES.md`, `GIT_WORKFLOW.md` (and `steam/` if targeting Steam).
   - **Skip:** `.template_sentinel`, `project.godot`, `icon.svg`, and `src/` so you don't overwrite your game.
2. **Point the test harnesses to your actual scenes:**
   - Update `res://src/ui/Main.tscn` in [`tests/test_focus_graph.gd`](tests/test_focus_graph.gd) and [`tests/capture_screenshots.gd`](tests/capture_screenshots.gd) to load your game's real main menu or gameplay scenes.
3. **Backfill docs from your existing code (skip `SEED.md`):**
   - Fill in `brand.json` with your game's title, slug, and existing save filename, then tell your Planner AI:
     > *"Scan this repository and backfill `AGENTS.md` (Design Invariants) and `docs/ARCHITECTURE.md` from what's already built. Do not overwrite existing game code."*
4. **Establish a green baseline:**
   - Run `python tools/run_tests.py`. Because the runner fails loudly on *any* `ERROR:` or `SCRIPT ERROR:` line, it may surface pre-existing Godot warnings—fix those first so future AI commits have a clean gate.

---

## Using Other AI Agents, CLIs & Godot MCP

This workflow is tuned for **Gemini (Planner) + Antigravity IDE (Builder)**, but the core architecture—`AGENTS.md` + `plans/HANDOFF.md` + `tools/run_tests.py`—is plain Markdown and Python, so you can plug in almost any coding agent or Godot tooling:

### Plugging in Other Agents

| Agent / Tool | How to Wire It Up |
| :--- | :--- |
| **Antigravity IDE** *(default)* | Reads `AGENTS.md`, `.agents/skills/`, and `plans/HANDOFF.md` natively. Type **`go`** to run the Active Batch. |
| **Antigravity CLI (`agy`)** | Shares the same core engine and rules as Antigravity IDE. Run `agy` in your project folder and type **`go`**, or script unattended runs with `agy -p "..."` using your preferred CLI mode (`default`, `accept-edits`, `auto`). |
| **Claude Code** | Add a 2-line `CLAUDE.md` at the repo root (`Read AGENTS.md first. Execute the Active Batch in plans/HANDOFF.md and verify with python tools/run_tests.py.`) so `AGENTS.md` stays the single source of truth. |
| **Cursor / Windsurf** | Point `.cursor/rules/` (or `.windsurfrules`) at `AGENTS.md` instead of duplicating rules—keeps doc budgets tight and prevents drift. |
| **GitHub Copilot / Codex / OpenCode** | `.github/copilot-instructions.md` is already wired to `AGENTS.md`; Codex and OpenCode read `AGENTS.md` directly. |
| **Any Planner AI** *(Gemini, Claude, ChatGPT)* | Any chat model can act as the Planner: have it write small numbered plans in `plans/` and set `plans/HANDOFF.md` to `READY_FOR_AG`, then hand off to your coding agent. |

### Pairing with Godot MCP, Skills Plugins & Asset Generators

- **Godot MCP servers (e.g., Godot MCP Pro):** Complementary to this template. This repo uses a **headless CLI-first** verification gate (`tools/run_tests.py` + `tools/capture_screenshots.py`, no editor required), while MCP plugins let your agent edit scenes live in the Godot editor and inspect runtime state. Keep `plans/HANDOFF.md` + `tools/run_tests.py` as your commit gate on top of MCP edits. *(Windows tip: if the Godot editor is open via MCP, run `python tools/run_tests.py --skip-import` to avoid `.godot/` import lock contention.)*
- **Godot skills plugins (e.g., GodotPrompter):** Compatible alongside `.agents/skills/godot4/SKILL.md`. Let external skill packs provide general Godot 4 patterns while keeping `AGENTS.md` and `docs/GODOT_GOTCHAS.md` focused on your project's design invariants, controller focus rules, and Steam/export guardrails.
- **Asset generation (e.g., Gemini / Nano Banana):** Generating art or audio with Gemini *during planning* and staging files in the repo before handing off `plans/HANDOFF.md` is the intended pattern—it keeps the coding agent focused purely on GDScript and scenes. If you're shipping on Steam and want to avoid Steam's Pre-Generated AI disclosure for v1 store art, `tools/build_brand_assets.py` generates clean programmatic icons and capsules from `brand.json`.

---

## The 4 Human Gates

AI handles the plumbing; you make the creative calls at four short checkpoints:
1. **Gate 1 — Vertical Slice (5 min):** Play the greybox core loop (`Plans 001–004`). Confirm the core mechanic feels good before investing in polish.
2. **Gate 2 — Aesthetic & Audio Lock (15 min):** Lock in your palette, typography, and audio vibe before scaling content.
3. **Gate 3 — Pre-Beta Playtest (20–30 min):** Play end-to-end on target hardware (controller / Steam Deck / ultrawide) and log friction in `PLAYTEST_NOTES.md`.
4. **Gate 4 — Release Sign-Off:** Swap Spacewar `480` in `brand.json` / `steam/steam_config.json` for your real Steam AppIDs and walk through `docs/STEAM_RELEASE_CHECKLIST.md`.

---

## Key Commands

```bash
# Static test-hygiene & doc byte-budget audit (no Godot binary needed)
python tools/run_tests.py --audit-only

# Full sequential headless verification (import -> unit tests -> focus graph -> boot quit)
python tools/run_tests.py

# Fast GDScript iteration (skip --import)
python tools/run_tests.py --skip-import

# Capture GPU screenshots (default 1280x800 Steam Deck 16:10, or --preset 21x9 / 1080p / all)
python tools/capture_screenshots.py

# Generate starter programmatic brand icon & capsule preview from brand.json
python tools/build_brand_assets.py
```

---

## Repository Layout

- [`TEMPLATE_GUIDE.md`](TEMPLATE_GUIDE.md) — Deep dive into how every file works and how to evolve the template itself.
- [`SEED.md`](SEED.md) — 1-page game input contract.
- [`PLAYTEST_NOTES.md`](PLAYTEST_NOTES.md) — Raw playtest scratchpad for automated triage into polish plans.
- [`AGENTS.md`](AGENTS.md) — Universal Godot 4.8, controller-first, and workflow guardrails.
- [`brand.json`](brand.json) — Single source of truth for title, palette, save filename, and Steam AppIDs.
- [`plans/`](plans/README.md) — Numbered task plans, `ROADMAP.md`, `HANDOFF.md` queue, and `decisions/` ADRs.
- [`docs/`](docs/README.md) — Living architecture, Godot gotchas, and Steam launch checklist.
- [`tests/`](tests/) — Headless unit tests (`run_tests.gd`), BFS focus-graph & copy-hygiene tests (`test_focus_graph.tscn`), and GPU screenshot harness (`capture_screenshots.tscn`).
- [`tools/`](tools/) — Python verification, screenshot, and programmatic brand asset scripts.

---

## Contributing, Feedback & Showcase

This template is actively evolving, and community input makes it better for everyone:

- **Feedback & ideas:** Hit a rough edge, a Godot 4.8 gotcha, or a workflow snag? Open an **Issue** or start a **Discussion** on this repo to let us know.
- **Contributions:** Pull requests are welcome—whether it's improving the test/screenshot scripts, adding adapters for other AI coding tools, or tightening the docs.
- **Built something with this?** Send us your project! Drop a link to your game, prototype, Steam page, itch.io page, or devlog in **Discussions** or an **Issue**—we'd love to check it out and feature community projects here.

---

## License

Released under the [MIT License](LICENSE). Use it freely for personal, jam, or commercial games.
