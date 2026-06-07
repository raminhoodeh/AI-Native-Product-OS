---
id: governance-review
title: Governance Review
category: governance
primary_output: outputs/analyses/<feature-name>-governance-review.md
requires_tools: none
status: ready
---

# Governance Review

## Purpose

Review a feature, especially an AI feature, for evals, guardrails, safety, observability, fallback, cost, latency, auditability, and launch readiness.

## Best For

- AI feature PRDs.
- Agentic workflows.
- User-facing generated content.
- High-risk workflow automation.
- Launch readiness for probabilistic systems.

## Inputs

- Required: Feature brief, PRD, prototype brief, or AI behavior contract.
- Optional: Expected behavior examples, rejected behavior examples, metrics, rollout plan, known risks.

## Context To Read

Read when relevant:

- `core/context-library/base/product-context.md`
- `core/context-library/base/user-context.md`
- `core/context-library/base/metrics.md`
- `core/context-library/base/design-system.md`
- `core/context-library/base/decision-log.md`
- `core/context-library/frameworks/strategy/ai-product-strategy.md`
- `core/governance/ai-behavior-contract.md`
- `core/governance/eval-set-template.md`
- `core/governance/guardrail-checklist.md`
- `core/governance/risk-register.md`
- `core/governance/cost-latency-worksheet.md`
- `core/governance/rollout-gates.md`
- `core/governance/audit-trail.md`
- `core/governance/kill-criteria.md`
- `core/governance/human-review-rubric.md`

## Steps

1. Identify whether the feature uses probabilistic AI behavior.
2. Classify risk categories: content, behavioral, economic, privacy, compliance, operational.
3. Check whether expected and rejected behavior are specified.
4. Check eval coverage: functional, edge case, safety, regression, and launch gates.
5. Check guardrails: input filtering, output filtering, rate limits, cost caps, refusal behavior.
6. Check observability: traces, model/version, latency, cost, user feedback, incident signals.
7. Check fallbacks and rollback: timeout, model failure, guardrail trip, cost cap, bad output.
8. Check audit trail and human review path.
9. Check rollout gates and kill criteria.
10. Recommend launch decision: proceed, proceed with conditions, hold, or redesign.

## Output

Write the result to:

```text
outputs/analyses/<feature-name>-governance-review.md
```

The output should include:

- Risk summary.
- Missing governance assets.
- Eval recommendations.
- Guardrail recommendations.
- Observability requirements.
- Fallback and rollback requirements.
- Cost and latency requirements.
- Audit trail requirements.
- Human review requirements.
- Rollout gate and kill criteria gaps.
- Launch recommendation.
- Required fixes before exposure to users.

## Quality Checklist

- [ ] Distinguishes demo readiness from production readiness.
- [ ] Covers content, behavioral, and economic failure modes.
- [ ] Includes eval and guardrail gaps.
- [ ] Includes fallback and rollback.
- [ ] Includes cost and latency where relevant.
- [ ] Includes audit trail and human review requirements.
- [ ] Includes rollout gates and kill criteria.
- [ ] Gives a clear launch recommendation.

## Follow-Up Workflows

- PRD Draft
- Metrics Framework
- Launch Checklist
- PRD Review Panel
