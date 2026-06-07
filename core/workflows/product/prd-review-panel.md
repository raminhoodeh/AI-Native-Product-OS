---
id: prd-review-panel
title: PRD Review Panel
category: product
primary_output: outputs/prds/<feature-name>-review-panel.md
requires_tools: none
status: ready
---

# PRD Review Panel

## Purpose

Review a PRD from multiple perspectives before stakeholder review or implementation.

## Best For

- Stress-testing a PRD.
- Finding missing assumptions.
- Preparing for cross-functional review.
- Surfacing conflicts between product, design, engineering, legal, research, and customer needs.

## Inputs

- Required: PRD or product proposal.
- Optional: Review focus, PRD stage, known concerns, selected reviewer perspectives.

## Context To Read

Read when relevant:

- `core/review-panels/personas/engineer-reviewer.md`
- `core/review-panels/personas/designer-reviewer.md`
- `core/review-panels/personas/executive-reviewer.md`
- `core/review-panels/personas/legal-advisor.md`
- `core/review-panels/personas/uxr-analyst.md`
- `core/review-panels/personas/customer-voice.md`
- `core/review-panels/personas/skeptic.md`
- `core/context-library/base/strategy-priorities.md`
- `core/context-library/base/user-context.md`
- `core/context-library/base/metrics.md`
- `core/context-library/base/stakeholders.md`
- `core/governance/README.md`
- `core/governance/ai-behavior-contract.md`
- `core/governance/risk-register.md`

## Steps

1. Identify the PRD stage and intended decision.
2. Extract problem, hypothesis, scope, metrics, rollout, risks, governance assets, and open questions.
3. Review from each relevant persona.
4. Separate blockers from concerns and suggestions.
5. Highlight conflicts between reviewers.
6. Produce prioritized changes to make before sharing.
7. Suggest follow-up workflows if gaps are material.

## Output

Write the result to:

```text
outputs/prds/<feature-name>-review-panel.md
```

The output should include:

- Executive summary.
- Findings by reviewer.
- Blockers.
- Major concerns.
- Suggested edits.
- Open questions.
- Governance gaps.
- Recommended next action.

## Quality Checklist

- [ ] Findings are specific to the PRD.
- [ ] Blockers are separated from non-blocking suggestions.
- [ ] Feedback references sections or claims from the PRD.
- [ ] Customer and user-research perspectives are included.
- [ ] Legal or safety risk is considered when relevant.
- [ ] AI behavior, eval, guardrail, fallback, and kill criteria gaps are flagged when relevant.
- [ ] Recommended next action is clear.

## Follow-Up Workflows

- PRD Draft
- Governance Review
- Metrics Framework
- Launch Checklist
