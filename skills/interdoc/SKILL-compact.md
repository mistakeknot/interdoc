---
name: interdoc-engine
description: Deprecated compatibility shim redirecting to interwatch:aleph-docs (generate/fix mode).
---

# interdoc-engine (Shim → `interwatch:aleph-docs`)

**Deprecated:** Use **`interwatch:aleph-docs`** (`generate` / `fix` mode) instead. `scripts/drift-fix.sh` remains active here.

Fallback: resolve `INTERDOC_ROOT` (`${CLAUDE_PLUGIN_ROOT}`) and `PROJECT_ROOT`, run `drift-fix.sh --dry-run` before applying fixes, update changed/manifest directories, and keep `CLAUDE.md` tool-config-only.
