# Core OS

`core/` is the runtime-neutral source of truth for the AI-Native Product Manager OS.

Adapters can translate this content for different AI coders, but the product architecture lives here.

## Folders

- `context-library/` reusable PM context, supporting source material, and reference frameworks.
- `templates/` artifact templates.
- `workflows/` runtime-neutral workflow definitions.
- `governance/` evals, guardrails, risk, rollout, and review assets.
- `review-panels/` reviewer personas and review workflows.
- `output-schemas/` expected output structures.

## Rule

Keep `core/` universal. Do not add runtime-specific setup, private company data, credentials, or local experiments here.

## First-Run Shelf

Start with `core/context-library/base/README.md`. It defines the 11 canonical context files a new user should fill to install their AI-native PM context layer.

## Workflow Source Of Truth

Use `core/workflows/README.md` and `core/workflows/workflow-routing.md` to choose workflows. Runtime adapters should translate those workflow definitions rather than creating separate workflow logic.
