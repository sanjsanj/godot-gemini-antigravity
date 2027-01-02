# Playtest Notes

> **Purpose:** Low-friction raw scratchpad for human playtest observations. Don't write specs here—just play the build for 15–20 minutes and dump raw bullets below.
>
> **How to triage:** Tell Gemini:
> *"Triage `PLAYTEST_NOTES.md` into numbered polish plans in `plans/`, queue compatible plans in `plans/HANDOFF.md`, and move triaged items to the archive."*

## Steam Deck Hardware Playtest Checklist
- [ ] **D-Pad / Trackpad Focus Navigation:** Navigate all primary screens and modals with D-Pad, Left Stick, and Trackpad (confirm focus highlight appears cleanly on gamepad input and hides on mouse/touch).
- [ ] **Readability & UI Scale (`1280x800`):** Verify all labels stay crisp (`>= 12px` floor), unclipped, and within vertical headroom on 7.0" LCD / 7.4" OLED screens (including any larger UI scale toggle).
- [ ] **Touchscreen Drag-Scroll:** Verify scrolling works smoothly when dragging directly on cards/buttons inside `ScrollContainer`s, not only on empty background space.

## Untriaged Notes

### Session `<YYYY-MM-DD>` — `<Device / Resolution / Input, e.g., Windows 21:9 + Xbox Controller>`

#### Bugs / Broken
- 

#### Feel / Pacing / Balance
- 

#### UI / Visual / Aspect Ratio
- 

#### Audio / Haptics
- 

#### Ideas / Later (Backlog)
- 

## Triage Rules (For Planner)
1. **Group by layer & risk:** Cluster tightly related UI or gameplay fixes into small, independently testable plans (`plans/<num>-<slug>.md`). Split multi-layer fixes into lettered subplans (`010a`, `010b`).
2. **Queue cleanly:** Put **1 active plan** in **Active Batch** in `plans/HANDOFF.md` (one verified commit per plan). Hold later plans under **Up Next (Held for Review Gate)**.
3. **Park non-urgent ideas:** Move "Ideas / Later" items to `plans/ROADMAP.md` (or a future v2 doc) instead of bloating the active batch.
4. **Keep this file clean:** After creating plans, move triaged bullets out of `## Untriaged Notes` into `## Triaged Archive` with their plan numbers (do not leave checked boxes in active sections).

## Triaged Archive
- *(Empty — triaged sessions will be logged here with plan numbers.)*
