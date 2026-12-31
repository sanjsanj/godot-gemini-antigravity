# Product & Dev Roadmap

> **Hygiene Rule:** Do NOT leave checked-off `- [x]` items cluttering active sections. Move meaningful completed milestones into `## Done`, or remove trivial completed items.
> **Priority Legend:** `[P0]` Release/validation blocker · `[P1]` High-impact core/UX friction · `[P2]` Launch readiness · `[P3]` Post-launch v1.1+ backlog.

## Gate 1 — Vertical Slice (`P0`)
- [ ] `[P0]` Fill out `SEED.md` and `brand.json`
- [ ] `[P0]` Bootstrap `docs/ARCHITECTURE.md` and vertical-slice plans (`001`–`004`)
- [ ] `[P0]` Playtest greybox core loop (5-minute fun/feel check)

## Gate 2 — Content & Aesthetic Lock (`P1`)
- [ ] `[P1]` Lock visual palette, typography, and audio direction
- [ ] `[P1]` Scale procedural/modular content and add Demo Mode flags

## Gate 3 — Polish & Pre-Beta (`P1`)
- [ ] `[P1]` Run ultrawide (`21:9` / `32:9`) and Steam Deck (`16:10`) screenshot checks via `python tools/capture_screenshots.py --preset all`
- [ ] `[P1]` Complete end-to-end controller playtest and triage `PLAYTEST_NOTES.md`
- [ ] `[P1]` Verify zero `SCRIPT ERROR:` / `ERROR:` via `python tools/run_tests.py`

## Gate 4 — Steamworks & Launch (`P2`)
- [ ] `[P2]` Replace Spacewar `480` with real Steam Full + Demo AppIDs in `brand.json`, `project.godot`, and `steam/steam_config.json`
- [ ] `[P2]` Generate programmatic brand assets & Steam store capsules
- [ ] `[P2]` Complete `docs/STEAM_RELEASE_CHECKLIST.md` and publish your game landing page (`/games/<slug>/`)

## Backlog — Post-Launch / v1.1+ (`P3`)
- *(Park non-urgent ideas and post-launch enhancements here during `PLAYTEST_NOTES.md` triage.)*

## Done
- Initialized project from `godot-template`.
