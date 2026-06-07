---
id: metrics-framework
title: Metrics Framework
category: metrics
primary_output: outputs/analyses/<feature-name>-metrics-framework.md
requires_tools: none
status: ready
---

# Metrics Framework

## Purpose

Define success metrics, guardrails, instrumentation needs, and evaluation logic for a feature or product area.

## Best For

- PRD success metrics.
- Experiment design.
- Launch readiness.
- AI feature evaluation.
- Post-launch analysis planning.

## Inputs

- Required: Feature, product area, or outcome.
- Optional: Baseline metrics, target, instrumentation constraints, launch plan.

## Context To Read

Read when relevant:

- `core/context-library/base/metrics.md`
- `core/context-library/base/product-context.md`
- `core/context-library/base/strategy-priorities.md`
- `core/context-library/base/user-context.md`
- `core/context-library/frameworks/strategy/ai-product-strategy.md`
- `core/governance/eval-set-template.md`
- `core/governance/llm-as-judge-template.md`
- `core/governance/cost-latency-worksheet.md`

## Steps

1. Define the product objective.
2. Pick one primary metric.
3. Define secondary metrics and guardrails.
4. Define metric formulas and segments.
5. Identify instrumentation events and properties.
6. For AI features, add quality, safety, cost, and latency metrics.
7. For AI features, define offline evals, human review, LLM-as-judge if useful, and online guardrail metrics.
8. Define readout timing, decision thresholds, and fail actions.

## Output

Write the result to:

```text
outputs/analyses/<feature-name>-metrics-framework.md
```

The output should include:

- Objective.
- Primary metric.
- Secondary metrics.
- Guardrails.
- Instrumentation plan.
- Segments.
- Decision thresholds.
- Readout plan.
- AI eval plan when relevant.

## Quality Checklist

- [ ] Primary metric maps to the desired user or business outcome.
- [ ] Guardrails protect against obvious harms.
- [ ] Metrics have clear definitions.
- [ ] Instrumentation needs are explicit.
- [ ] AI quality metrics are included when relevant.
- [ ] Eval and human review metrics are included for AI features.
- [ ] Includes decision thresholds.

## Follow-Up Workflows

- PRD Draft
- Impact Sizing
- Governance Review
- Launch Checklist
