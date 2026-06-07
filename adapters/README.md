# Runtime Adapters

Adapters translate the universal OS into runtime-specific instructions for AI coders.

The universal source of truth stays in `core/`. Adapter files should reference core workflows, templates, context, and governance assets rather than duplicating them unnecessarily.

## Supported Adapters

- `codex/`
- `claude-code/`
- `cursor/`
- `antigravity/`

Use `adapter-map.md` to choose the right runtime entry point.

The adapters are intentionally thin and point back to `core/workflows/`.

Use `workflow-index.md` for the workflow map.

Regenerate adapter wrappers with:

```text
python3 tools/generators/generate_adapters.py
```
