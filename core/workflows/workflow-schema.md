# Workflow Definition Schema

Use this schema for every workflow in `core/workflows/`.

```markdown
---
id: kebab-case-id
title: Human-readable title
category: context | product | research | strategy | communication | metrics | execution | governance
primary_output: outputs/<folder>/<artifact-name>.md
requires_tools: none | optional | required
status: draft | ready
---

# Workflow Title

## Purpose

One or two sentences describing the job this workflow performs.

## Best For

- Situation 1
- Situation 2

## Inputs

- Required input:
- Optional input:

## Context To Read

Read these files when relevant:

- `core/context-library/base/...`

## Steps

1. Step one.
2. Step two.
3. Step three.

## Output

Write the result to:

```text
outputs/<folder>/<artifact-name>.md
```

The output should include:

- Section 1
- Section 2

## Quality Checklist

- [ ] Criterion
- [ ] Criterion

## Follow-Up Workflows

- Workflow name
```

## Rules

- Prefer specific context over generic best practices.
- If context is missing, ask only for the minimum information needed.
- Keep outputs concise by default.
- Add assumptions explicitly.
- Do not invent metrics, quotes, customers, or stakeholder names.
- If using fictional examples, label them fictional.
