# Claude Code Setup

Claude Code instructions and slash-command wrappers live in this adapter:

```text
adapters/claude-code/CLAUDE.md
adapters/claude-code/.claude/skills/
```

Use `adapters/claude-code/CLAUDE.md` as the Claude Code project instruction file.

Each Claude skill is a thin wrapper around one universal workflow in `core/workflows/`.

If a wrapper and core workflow disagree, follow the core workflow.

For a guided setup, use `FIRST_SESSION.md`.

For verification, use `SETUP_CHECKLIST.md`.
