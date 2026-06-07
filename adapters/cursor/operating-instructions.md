# Cursor Operating Instructions

This adapter lets Cursor use the universal AI-Native Product Manager OS.

## Source Of Truth

Use:

- `core/context-library/base/` for user-owned context.
- `core/workflows/` for workflow definitions.
- `core/templates/base/` for artifact templates.
- `core/review-panels/personas/` for review perspectives.

## First-Run Prompt

```text
Read README.md, OS_MANIFEST.md, core/context-library/base/README.md, and core/workflows/workflow-routing.md.
Help me fill the minimum context files, then run core/workflows/product/prd-draft.md for my first product artifact.
```

## Workflow Use

Use `core/workflows/workflow-routing.md` to choose the workflow. Then follow the selected workflow file exactly.

## Output

Write generated work to `outputs/`.

Update context files only when the workflow says to do so or the user asks.
