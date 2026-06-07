# Governance Install Guide

Use this guide when your product work includes AI behavior, generated output, agentic workflows, or high-risk automation.

## Goal

By the end, the OS should define:

- What the AI should do.
- What the AI must not do.
- How behavior is evaluated.
- What guardrails are required.
- What risks are accepted.
- What happens when the system fails.
- When to pause, roll back, or redesign.

## Minimum Governance Kit

For any AI feature, create or reference:

1. `core/governance/ai-behavior-contract.md`
2. `core/governance/eval-set-template.md`
3. `core/governance/guardrail-checklist.md`
4. `core/governance/risk-register.md`
5. `core/governance/cost-latency-worksheet.md`
6. `core/governance/rollout-gates.md`
7. `core/governance/kill-criteria.md`

For higher-risk features, also use:

8. `core/governance/audit-trail.md`
9. `core/governance/human-review-rubric.md`
10. `core/governance/llm-as-judge-template.md`

## First Governance Review

Run:

```text
core/workflows/governance/governance-review.md
```

Use it after a PRD draft and before launch readiness.

## Readiness Rule

If the feature cannot be measured, gated, reviewed, or rolled back, it is not ready for real users.

Ship what you can measure. Hold what you cannot.
