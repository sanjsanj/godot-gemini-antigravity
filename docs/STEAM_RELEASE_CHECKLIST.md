# Steam Release Checklist

## 1. Steamworks Setup
- [ ] Register Full Game AppID and Demo AppID in Steamworks Partner portal.
- [ ] Update `brand.json`, `project.godot` (`config/full_steam_app_id`), and `steam/steam_config.json`.
- [ ] Configure Shared Steam Cloud root (`user://`) with the save filename from `brand.json`.
- [ ] Configure Steam Input / Controller support (Xbox, DualSense, Steam Deck verified layout).
  - For UI-heavy or hybrid mouse/gamepad titles on Steam Deck, consider **"Gamepad with Mouse Trackpad"** (Right Trackpad = *As Mouse*, Left Trackpad = *Scroll Wheel*, D-Pad/Sticks/Face & Shoulder Buttons = *Standard Gamepad*) alongside full gamepad navigation (`JOY_BUTTON_A`/`B`, `JOY_BUTTON_RIGHT_STICK`, `JOY_BUTTON_START`, `InputEventPanGesture`, and Right Stick scroll fallback).

## 2. Build & Export Hygiene
- [ ] Ensure `config/steam_enable_in_editor=false` in `project.godot` and neither `steam_appid.txt` nor `export_credentials.cfg` is committed (tracking `export_presets.cfg` is safe).
- [ ] Exclude `tests/*`, `tools/*`, `steam/*`, `builds/*`, `docs/*`, `plans/*`, `raw_videos/*`, `SEED.md`, and `PLAYTEST_NOTES.md` from all export presets.
- [ ] Disable `debug/export_console_wrapper=0` on release desktop presets.
- [ ] Bundle `THIRD_PARTY_NOTICES.txt` (including fonts/libraries) in release exports.
- [ ] Run `python tools/build_release.py --check-only` (and `python tools/build_release.py` to export + smoke-test Windows/Linux builds).
- [ ] Verify `python tools/run_tests.py` passes with 0 failures and 0 engine errors.

## 3. Store Assets & Compliance
- [ ] Generate all required Steam Store & Library capsules (programmatic/non-AI vector art avoids Steam Pre-Generated AI disclosure).
- [ ] Capture clean `1920x1080` store screenshots via `python tools/capture_screenshots.py --preset 1080p`.
- [ ] If localized, configure the Steamworks Supported Languages matrix and verify CJK/Cyrillic `SystemFont` fallbacks on Windows and SteamOS.
- [ ] Set support email (from `brand.json`), privacy policy page (`/privacy/`), and game landing page (`/games/<slug>/`) from your website.
- [ ] Complete Steamworks age rating questionnaire and pricing/launch discount setup.
