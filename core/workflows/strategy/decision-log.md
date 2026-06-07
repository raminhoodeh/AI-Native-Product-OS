---
id: decision-log
title: Decision Log
category: strategy
primary_output: core/context-library/base/decision-log.md
requires_tools: none
status: ready
---

# Decision Log

## Purpose

Capture an important product decision with context, options, rationale, risks, and revisit criteria.

## Best For

- Scope decisions.
- Roadmap tradeoffs.
- Strategy calls.
- Launch gates.
- Reversing or superseding old decisions.

## Inputs

- Required: Decision or decision question.
- Optional: Options considered, stakeholders, evidence, risks, date, owner.

## Context To Read

Read when relevant:

- `core/context-library/base/decision-log.md`
- `core/context-library/base/strategy-priorities.md`
- `core/context-library/base/metrics.md`
- `core/context-library/base/stakeholders.md`
- `core/context-library/base/product-context.md`

## Steps

1. Clarify whether the decision is proposed, decided, reversed, or superseded.
2. Record the context and decision owner.
3. List options considered.
4. Explain the decision and rationale.
5. State risks accepted.
6. State what would change the decision.
7. Update the decision index if appropriate.

## Output

Write or append the result to:

```text
core/context-library/base/decision-log.md
```

If generating a standalone artifact, write to:

```text
outputs/decisions/<decision-name>.md
```

The output should include:

- Decision.
- Date.
- Owner.
- Status.
- Context.
- Options considered.
- Rationale.
- Risks accepted.
- Revisit criteria.
- Follow-up.

## Quality Checklist

- [ ] Decision is stated plainly.
- [ ] Alternatives are captured.
- [ ] Rationale is specific.
- [ ] Risks and revisit criteria are explicit.
- [ ] Does not erase previous decision history.

## Follow-Up Workflows

- Strategy Memo
- Roadmap Update
- Stakeholder Update
