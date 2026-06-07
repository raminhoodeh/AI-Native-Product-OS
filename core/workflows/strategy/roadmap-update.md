---
id: roadmap-update
title: Roadmap Update
category: strategy
primary_output: outputs/roadmaps/<period>-roadmap-update.md
requires_tools: none
status: ready
---

# Roadmap Update

## Purpose

Create or update a roadmap view grounded in strategy, current bets, metrics, decisions, and tradeoffs.

## Best For

- Quarterly planning.
- Roadmap refresh.
- Executive or team alignment.
- Communicating changes in priority.
- Turning PRDs and decisions into a coherent plan.

## Inputs

- Required: Planning period or roadmap question.
- Optional: Active initiatives, constraints, resourcing, deadlines, dependencies.

## Context To Read

Read when relevant:

- `core/context-library/base/strategy-priorities.md`
- `core/context-library/base/business-info.md`
- `core/context-library/base/product-context.md`
- `core/context-library/base/metrics.md`
- `core/context-library/base/decision-log.md`
- `core/context-library/base/stakeholders.md`
- `core/templates/base/roadmap-template.md`

## Steps

1. Identify the planning period and audience.
2. Pull current objectives, bets, and priority rules.
3. List candidate initiatives and known constraints.
4. Group initiatives into themes.
5. Sequence work based on dependencies, impact, confidence, and resourcing.
6. Call out changes from the prior roadmap if known.
7. Define risks, decisions needed, and communication notes.

## Output

Write the result to:

```text
outputs/roadmaps/<period>-roadmap-update.md
```

The output should include:

- Roadmap summary.
- Themes.
- Initiative table.
- Now / Next / Later or quarterly view.
- Dependencies.
- Decisions needed.
- Risks.
- Communication notes.

## Quality Checklist

- [ ] Roadmap ties back to strategy.
- [ ] Includes explicit tradeoffs and non-goals.
- [ ] Does not overstate certainty.
- [ ] Calls out dependencies and risks.
- [ ] Is written for the intended audience.

## Follow-Up Workflows

- Stakeholder Update
- Decision Log
- PRD Draft
- Impact Sizing
