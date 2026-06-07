# Adapter Map

Use this file to choose the right runtime adapter.

| Runtime | Primary File | Supporting Files | Source Of Truth |
| --- | --- | --- | --- |
| Codex | `adapters/codex/AGENTS.md` | `adapters/codex/install.md` | `core/workflows/` |
| Claude Code | `adapters/claude-code/CLAUDE.md` | `adapters/claude-code/.claude/skills/` | `core/workflows/` |
| Cursor | `adapters/cursor/.cursorrules` | `adapters/cursor/operating-instructions.md` | `core/workflows/` |
| Antigravity | `adapters/antigravity/operating-instructions.md` | `adapters/antigravity/install.md` | `core/workflows/` |

## Adapter Rule

Adapters should stay thin.

They should tell the runtime how to:

- Find the context library.
- Select workflows.
- Read templates and review personas.
- Write outputs.
- Avoid private or local material.

They should not duplicate workflow logic. Workflow logic belongs in `core/workflows/`.

## Workflow Index

Use `adapters/workflow-index.md` for the workflow map.

Regenerate it with:

```text
python3 tools/generators/generate_adapters.py
```

## First Session

After choosing an adapter, use `FIRST_SESSION.md` to install context and create the first artifact.
