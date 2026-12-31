# Steam Release Checklist

## 1. Steamworks Setup
- [ ] Register Full Game AppID and Demo AppID in Steamworks Partner portal.
- [ ] Update `brand.json`, `project.godot` (`config/full_steam_app_id`), and `steam/steam_config.json`.
- [ ] Configure Shared Steam Cloud root (`user://`) with the save filename from `brand.json`.
- [ ] Configure Steam Input / Controller support (Xbox, DualSense, Steam Deck verified layout).

## 2. Build & Export Hygiene
- [ ] Ensure `config/steam_enable_in_editor=false` in `project.godot` and neither `steam_appid.txt` nor `export_credentials.cfg` is committed (tracking `export_presets.cfg` is safe).
- [ ] Exclude `tests/*`, `tools/*`, `steam/*`, `builds/*`, `docs/*`, `plans/*`, `raw_videos/*`, `SEED.md`, and `PLAYTEST_NOTES.md` from all export presets.
- [ ] Disable `debug/export_console_wrapper=0` on release desktop presets.
- [ ] Bundle `THIRD_PARTY_NOTICES.txt` (including fonts/libraries) in release exports.
- [ ] Verify `python tools/run_tests.py` passes with 0 failures and 0 engine errors.

## 3. Store Assets & Compliance
- [ ] Generate all required Steam Store & Library capsules (programmatic/non-AI vector art avoids Steam Pre-Generated AI disclosure).
- [ ] Capture clean `1920×1080` store screenshots via `python tools/capture_screenshots.py --preset 1080p`.
- [ ] Set support email (from `brand.json`), privacy policy page (`/privacy/`), and game landing page (`/games/<slug>/`) from your studio website.
- [ ] Complete Steamworks age rating questionnaire and pricing/launch discount setup.
