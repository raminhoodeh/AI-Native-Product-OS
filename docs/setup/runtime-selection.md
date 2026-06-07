# Runtime Selection

The AI-Native Product Manager OS works in any AI coder that can read and edit a local workspace.

Pick the runtime you already use most often. The OS source of truth remains the same:

```text
core/context-library/
core/workflows/
core/templates/
core/review-panels/
```

## Quick Choice

| Runtime | Use If | Start File |
| --- | --- | --- |
| Codex | You want a coding-agent style workspace with strong repo editing and terminal workflows | `adapters/codex/AGENTS.md` |
| Claude Code | You want Claude Code slash-command wrappers around the universal workflows | `adapters/claude-code/CLAUDE.md` |
| Cursor | You want editor-native AI assistance while working in files | `adapters/cursor/.cursorrules` |
| Antigravity | You want a broader AI-coder environment and guided operating instructions | `adapters/antigravity/operating-instructions.md` |

## Runtime Principles

- Runtime choice should not change the OS structure.
- Runtime adapters should stay thin.
- Workflow logic lives in `core/workflows/`.
- User-owned context lives in `core/context-library/base/`.
- Generated work lives in `outputs/`.
- Local private material lives in `.local/`.

## Startup Prompts

### Codex

```text
Read adapters/codex/AGENTS.md, OS_MANIFEST.md, core/context-library/base/README.md, and core/workflows/workflow-routing.md. Help me install the AI-Native Product Manager OS and run my first workflow.
```

### Claude Code

```text
Read adapters/claude-code/CLAUDE.md, OS_MANIFEST.md, core/context-library/base/README.md, and core/workflows/workflow-routing.md. Help me install the AI-Native Product Manager OS and run my first workflow.
```

### Cursor

```text
Read adapters/cursor/.cursorrules, OS_MANIFEST.md, core/context-library/base/README.md, and core/workflows/workflow-routing.md. Help me install the AI-Native Product Manager OS and run my first workflow.
```

### Antigravity

```text
Read adapters/antigravity/operating-instructions.md, OS_MANIFEST.md, core/context-library/base/README.md, and core/workflows/workflow-routing.md. Help me install the AI-Native Product Manager OS and run my first workflow.
```

## Switching Runtime

You can switch runtimes without moving your OS context.

The important files stay in:

- `core/context-library/base/`
- `outputs/`

Only the adapter entry file changes.
