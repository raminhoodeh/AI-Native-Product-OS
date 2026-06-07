---
id: impact-sizing
title: Impact Sizing
category: metrics
primary_output: outputs/analyses/<feature-name>-impact-sizing.md
requires_tools: none
status: ready
---

# Impact Sizing

## Purpose

Estimate the potential value of a feature, strategy, or product bet using explicit assumptions and measurable inputs.

## Best For

- Prioritization.
- PRD business case.
- Roadmap planning.
- Strategy tradeoff.
- Deciding whether more research is needed.

## Inputs

- Required: Feature, user problem, or opportunity.
- Optional: Baseline metrics, funnel data, customer count, pricing, adoption assumptions, confidence.

## Context To Read

Read when relevant:

- `core/context-library/base/business-info.md`
- `core/context-library/base/product-context.md`
- `core/context-library/base/user-context.md`
- `core/context-library/base/metrics.md`
- `core/context-library/base/strategy-priorities.md`

## Steps

1. Define the outcome being sized.
2. Identify the affected user or customer segment.
3. Estimate reach, adoption, frequency, conversion, retention, revenue, or cost impact.
4. State assumptions plainly.
5. Calculate low, medium, and high cases where possible.
6. Identify risks, confidence, and missing data.
7. Recommend whether to build, research, instrument, or hold.

## Output

Write the result to:

```text
outputs/analyses/<feature-name>-impact-sizing.md
```

The output should include:

- Opportunity summary.
- Inputs and assumptions.
- Sizing model.
- Low / medium / high estimates.
- Confidence.
- Risks.
- Recommendation.

## Quality Checklist

- [ ] Assumptions are explicit.
- [ ] Uses existing metric definitions when available.
- [ ] Separates reach, adoption, and impact.
- [ ] Includes confidence and uncertainty.
- [ ] Does not invent false precision.

## Follow-Up Workflows

- Metrics Framework
- PRD Draft
- Strategy Memo
- Roadmap Update
