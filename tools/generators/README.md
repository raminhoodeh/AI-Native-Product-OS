# Generators

Generators translate the runtime-neutral OS into runtime-specific adapter files.

## Adapter Generator

Run from the repository root:

```text
python3 tools/generators/generate_adapters.py
```

The generator reads `core/workflows/` and writes:

- `adapters/workflow-index.md`
- `adapters/claude-code/.claude/skills/README.md`
- `adapters/claude-code/.claude/skills/<workflow-id>/SKILL.md`

Check sync without writing:

```text
python3 tools/generators/generate_adapters.py --check
```

## Rule

Adapter files should stay thin. Workflow logic belongs in `core/workflows/`.
