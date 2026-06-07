---
id: launch-checklist
title: Launch Checklist
category: execution
primary_output: outputs/roadmaps/<feature-name>-launch-checklist.md
requires_tools: none
status: ready
---

# Launch Checklist

## Purpose

Create a launch readiness plan that covers product, engineering, design, data, support, GTM, governance, and rollback.

## Best For

- Preparing a feature launch.
- Launch readiness review.
- Cross-functional owner alignment.
- AI feature rollout gates.
- Reducing operational surprises.

## Inputs

- Required: Feature or PRD.
- Optional: Launch date, audience, rollout type, owners, known risks, support or GTM needs.

## Context To Read

Read when relevant:

- `core/context-library/base/product-context.md`
- `core/context-library/base/stakeholders.md`
- `core/context-library/base/metrics.md`
- `core/context-library/base/design-system.md`
- `core/context-library/base/decision-log.md`
- `core/templates/base/launch-checklist-template.md`
- `core/governance/rollout-gates.md`
- `core/governance/guardrail-checklist.md`
- `core/governance/cost-latency-worksheet.md`
- `core/governance/audit-trail.md`
- `core/governance/kill-criteria.md`

## Steps

1. Identify launch type: internal, beta, phased rollout, experiment, or GA.
2. Define audience, eligibility, and rollout gates.
3. List product, engineering, design, data, support, GTM, legal, and governance tasks.
4. Assign owners and due dates where possible.
5. Define metrics, dashboards, alerts, and readout timing.
6. Define rollback, kill switch, and customer communication plan.
7. For AI features, verify behavior contract, evals, guardrails, cost and latency, audit trail, and human review path.
8. Call out unresolved blockers.

## Output

Write the result to:

```text
outputs/roadmaps/<feature-name>-launch-checklist.md
```

The output should include:

- Launch summary.
- Owner table.
- Readiness checklist.
- Rollout plan.
- Metrics and monitoring.
- Support and communication.
- Risks and rollback.
- Governance readiness for AI features.
- Blockers.

## Quality Checklist

- [ ] Owners are named or clearly marked missing.
- [ ] Rollout gates are measurable.
- [ ] Rollback or kill criteria are included.
- [ ] Support and communication are addressed.
- [ ] Metrics and readout timing are defined.
- [ ] AI-specific governance is included when relevant.
- [ ] Cost, latency, audit, and human review are checked for AI features.

## Follow-Up Workflows

- Governance Review
- Metrics Framework
- Stakeholder Update
- Meeting Notes
