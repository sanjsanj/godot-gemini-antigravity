# Copilot Instructions — Godot 4.8 Game Template

> **Template Protection:** If `.template_sentinel` exists (or folder is `godot-template`), **STOP** before making game-specific edits; redirect to a new cloned repo (`<game-slug>`). After changing `godot-template`, ask whether to cascade those changes into other project folders based on this template.

Single source of truth for all project invariants, guardrails, and workflows lives in:
- **`AGENTS.md`** — Core design invariants, non-negotiable guardrails, verification, and workflow.
- **`docs/GODOT_GOTCHAS.md`** — Verified Godot 4.8, GLSL (`gl_compatibility`), UI focus, save, and Steam gotchas.
- **`docs/ARCHITECTURE.md`** — System map and runtime invariants.

## Verification
```powershell
python tools/run_tests.py
```
