---
id: spec-to-prototype
title: Spec To Prototype
category: product
primary_output: outputs/prototypes/<feature-name>-prototype-brief.md
requires_tools: optional
status: ready
---

# Spec To Prototype

## Purpose

Turn a PRD, feature brief, or product idea into a prototype-ready brief for an AI coder, design tool, or prototyping environment.

## Best For

- Moving from spec to clickable prototype.
- Generating implementation prompts.
- Creating design-reviewable flows.
- Testing interaction patterns quickly.

## Inputs

- Required: PRD, feature brief, or user flow.
- Optional: Target platform, design system, technical constraints, fidelity level.
- Optional: Prototype tool preference.

## Context To Read

Read when relevant:

- `core/context-library/base/product-context.md`
- `core/context-library/base/user-context.md`
- `core/context-library/base/design-system.md`
- `core/context-library/base/metrics.md`
- `core/templates/base/prd-template.md`

## Steps

1. Extract the core user flow and desired behavior.
2. Identify screens, states, components, and data needed.
3. Define UX states: default, loading, empty, error, success, permission denied, degraded.
4. Define interaction constraints and non-goals.
5. Translate requirements into a prototype brief or AI-coder build prompt.
6. Include acceptance criteria for visual and interaction review.
7. Keep prototype scope small enough to validate the riskiest assumption.

## Output

Write the result to:

```text
outputs/prototypes/<feature-name>-prototype-brief.md
```

The output should include:

- Prototype goal.
- Target user.
- Core flow.
- Screens and states.
- Data assumptions.
- Interaction details.
- Acceptance criteria.
- Suggested build prompt.

## Quality Checklist

- [ ] Prototype validates a specific product assumption.
- [ ] Includes all important UI states.
- [ ] Uses product terminology from the design system.
- [ ] Avoids expanding beyond the PRD scope.
- [ ] Includes acceptance criteria a reviewer can inspect.

## Follow-Up Workflows

- PRD Review Panel
- Governance Review
- User Research Synthesis
