# Antigravity Operating Instructions

This adapter lets Antigravity use the universal AI-Native Product Manager OS.

## Source Of Truth

Use `core/`.

Important files:

- `core/context-library/base/README.md`
- `core/workflows/README.md`
- `core/workflows/workflow-routing.md`
- `core/templates/base/`
- `core/review-panels/personas/`

## First Run

1. Read `README.md` and `OS_MANIFEST.md`.
2. Read `core/context-library/base/README.md`.
3. Help the user fill the first five context files.
4. Use `core/workflows/product/prd-draft.md` for the first artifact.
5. Use `core/workflows/product/prd-review-panel.md` for review.
6. Ask what context was missing and update the smallest relevant context file.

## Workflow Rule

Always choose workflows through `core/workflows/workflow-routing.md`.

Then follow the selected workflow's:

- Inputs
- Context To Read
- Steps
- Output
- Quality Checklist

## Safety

- Keep generated work in `outputs/`.
- Keep private files in `.local/`.
- Do not add credentials, private data, local paths, or generated dependencies to the distributable OS.
