# Game Seed — `<Working Title>`

> **TEMPLATE WARNING (FOR HUMANS & AI):** If `.template_sentinel` exists in this repo (or you are inside the template repository), **STOP** — do not fill this out in place. Copy/clone the template into a new folder (`<new-game-slug>`), delete `.template_sentinel`, and run `git init -b main` first (or use GitHub's **"Use this template"** button).
>
> **Purpose:** The single 1-page input contract that boots a new game from idea to vertical slice. Fill this out in 10 minutes, then ask Gemini:
> *"Read `SEED.md`, update `brand.json`, `project.godot`, `AGENTS.md`, and `docs/ARCHITECTURE.md`, and queue the vertical-slice plans (`001`–`004`) in `plans/HANDOFF.md`."*

## 1. Identity & Hook
- **Working Title:** `<Title>`
- **One-Line Pitch:** `<Genre + unique twist + emotional payoff in one sentence>`
- **Target Audience / Comp Titles:** `<e.g., Balatro meets Mini Metro; 10-minute session players on Steam Deck>`
- **Studio / Publisher:** `<Studio Name>` (`<website>`, `<support@example.com>`)

## 2. Core Loop & Controls
- **Core Verb (5-second loop):** `<What the player does moment-to-moment>`
- **Session Loop (2–10 minute loop):** `<Start → Challenge/Flow → Resolution → Meta/Unlock>`
- **Primary Input:** `<Controller-first / Mouse / Touch — specify exact bindings and whether keyboard is supported>`
- **Fail State / Stakes:** `<Zero-fail / score chase / roguelite run / puzzle clear>`

## 3. Design Pillars (3–5 Non-Negotiables)
1. `<Pillar 1 — e.g., Readable in 2 seconds with zero text tutorial>`
2. `<Pillar 2 — e.g., Native Steam Deck 16:10 + ultrawide 21:9/32:9 support>`
3. `<Pillar 3 — e.g., Deterministic procedural content/art — zero pre-generated AI art>`

## 4. Visual & Audio Direction
- **Aesthetic Style:** `<e.g., Procedural GLSL shaders + geometric vector UI / flat minimalist / pixel>`
- **Palette (copy into `brand.json`):**
  - Background: `#060B14`
  - Primary: `#38BDF8`
  - Accent: `#FFE06B`
  - Secondary / Success: `#6EE7B7`
- **Audio Approach:** `<e.g., Synthesized procedural loops normalized to -18 LUFS + lightweight UI acoustic SFX>`
- **Asset Strategy:** `<100% programmatic/procedural | bespoke | hybrid>`

## 5. Scope, Platforms & Release Target
- **Target Platforms:** Windows Desktop + Linux / Steam Deck (optional: Android/Console later)
- **Content Volume (v1):** `<e.g., 12 levels / 3 modes / 15 achievements>`
- **Demo Scope:** `<What is unlocked in the free Steam Demo vs. Full Game CTA>`
- **Target Price Tier:** `<e.g., $4.99–$9.99 micro-AA>`

## 6. Gate 1 — Vertical Slice Acceptance Criteria
Before spending any time on polish, achievements, or store assets, the playable greybox (`Plans 001–004`) must prove:
- [ ] Core loop is playable end-to-end with controller (and mouse if applicable)
- [ ] One complete session runs from title → gameplay → summary → replay without dead ends
- [ ] `python tools/run_tests.py` passes with 0 engine errors
- [ ] Human 5-minute playtest confirms the core verb *feels good*
