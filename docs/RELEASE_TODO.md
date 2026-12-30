# Release TODO

> **Hygiene Rule:** Do NOT leave checked-off `- [x]` items cluttering active sections. Move meaningful completed milestones into `## Done`, or remove trivial completed items.

## Gate 1 — Vertical Slice
- [ ] Fill out `SEED.md` and `brand.json`
- [ ] Bootstrap `docs/ARCHITECTURE.md` and vertical-slice plans (`001`–`004`)
- [ ] Playtest greybox core loop (5-minute fun/feel check)

## Gate 2 — Content & Aesthetic Lock
- [ ] Lock visual palette, typography, and audio direction
- [ ] Scale procedural/modular content and add Demo Mode flags

## Gate 3 — Polish & Pre-Beta
- [ ] Run ultrawide (`21:9` / `32:9`) and Steam Deck (`16:10`) screenshot checks via `python tools/capture_screenshots.py --preset all`
- [ ] Complete end-to-end controller playtest and triage `PLAYTEST_NOTES.md`
- [ ] Verify zero `SCRIPT ERROR:` / `ERROR:` via `python tools/run_tests.py`

## Gate 4 — Steamworks & Launch
- [ ] Replace Spacewar `480` with real Steam Full + Demo AppIDs in `brand.json`, `project.godot`, and `steam/steam_config.json`
- [ ] Generate programmatic brand assets & Steam store capsules
- [ ] Complete `docs/STEAM_RELEASE_CHECKLIST.md` and publish your game landing page (`/games/<slug>/`)

## Done
- Initialized project from `godot-template`.
