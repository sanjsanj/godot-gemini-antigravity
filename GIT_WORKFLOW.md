# Git Workflow & Release Process

This repository uses a lightweight 3-tier branching model so future updates can be queued in advance without blocking high-priority bugfixes or user feedback.

## Branch Structure

| Branch | Purpose | Target Channel |
| :--- | :--- | :--- |
| `main` | Always matches what is currently live for players. | Live / Production |
| `beta` | Integration branch for queued updates or fixes awaiting confirmation. | Public Test / Beta |
| `feat/<name>` | Isolated future updates branched from `main`. | Local / Dev |
| `fix/<name>` | High-priority bugfixes or feedback branched from `main`. | Local / Dev -> `beta` or `main` |

## Workflows

### Queuing Future Updates (Normal Lane)
1. Branch off `main`: `git checkout -b feat/<name> main`
2. Develop normally without modifying `main`.
3. To run an optional public test, merge into `beta` and tag a pre-release (e.g., `v1.3.0-beta.1`).
4. Once confirmed, merge the specific `feat/<name>` branch into `main` and tag the live release (e.g., `v1.3.0`). Avoid merging `beta` directly into `main` if `beta` contains other unready features.

### High-Priority Bugs & User Feedback (Fast Lane)
1. Always branch off `main` (never `beta`) so unfinished features are never bundled into a patch:
   `git checkout -b fix/<name> main`
2. *(Optional public test)* Merge `fix/<name>` into `beta` and push a test build so players can confirm the fix.
3. Merge `fix/<name>` into `main` and tag the patch release (e.g., `v1.2.1`).
4. Sync forward by merging `main` back into `beta` and rebasing active `feat/` branches onto `main`.

## Versioning & Maintenance
- **Live releases:** `vMAJOR.MINOR.PATCH` (e.g., `v1.2.0`, `v1.2.1`)
- **Public test builds:** `vMAJOR.MINOR.PATCH-beta.N` (e.g., `v1.3.0-beta.1`)
- **Resetting `beta`:** If `beta` accumulates stale experiments, recreate it from `main` and re-merge only the active branches currently under test.
