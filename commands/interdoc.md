---
name: interdoc
description: "Deprecated compatibility command redirecting to interwatch:aleph-docs (generate/update/fix mode)."
---

# /interdoc (Compatibility Command → `interwatch:aleph-docs`)

> **Deprecated:** `/interdoc` has been consolidated into **`interwatch:aleph-docs`** (`generate`, `update`, and `fix` modes). Load and follow **`interwatch:aleph-docs`** instead.

This command should:
- Route directly to **`interwatch:aleph-docs`** (`generate` / `update` / `fix` mode)
- Preserve dry-run mode when explicitly requested by the user
- Preserve any required independent review gate (optional critique via `interwatch:aleph-docs` `references/review-phase.md`)
- Fall back to `interdoc:interdoc-engine` (`skills/interdoc/SKILL.md`) and `scripts/drift-fix.sh` only if `interwatch` is not installed
