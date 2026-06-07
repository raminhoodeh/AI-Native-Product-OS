---
id: business-context-drafter
title: Business Context Drafter
category: context
primary_output: core/context-library/base/business-info.md
requires_tools: none
status: ready
---

# Business Context Drafter

## Purpose

Turn a messy business or product brain dump into structured company, customer, market, and goal context.

## Best For

- First OS setup.
- New product area setup.
- Founder or PM onboarding.
- Making later PRDs and strategy docs specific to the business.

## Inputs

- Required: A free-form description of the company, product, market, customer, and current goals.
- Optional: Website, public docs, pitch deck, roadmap, or pricing notes.
- Optional: Known competitors or substitutes.

## Context To Read

Read when available:

- `core/context-library/base/business-info.md`
- `core/context-library/base/product-context.md`
- `core/context-library/base/strategy-priorities.md`
- `core/context-library/frameworks/strategy/ai-product-strategy.md`

## Steps

1. Ask for a short product and company brain dump if none is provided.
2. Extract company snapshot, customer and buyer, business model, market, and current goals.
3. Separate known facts from assumptions.
4. Flag missing context that would materially improve future workflows.
5. Draft or update `business-info.md`.
6. Suggest which context file should be filled next.

## Output

Write the result to:

```text
core/context-library/base/business-info.md
```

The output should include:

- Company snapshot.
- Customer and buyer.
- Commercial model.
- Market.
- Company goals.
- Explicit assumptions and gaps.

## Quality Checklist

- [ ] Names the actual customer, buyer, and user separately when possible.
- [ ] Captures business model and current goals.
- [ ] Includes competitors or substitutes if known.
- [ ] Separates facts from assumptions.
- [ ] Avoids generic company language.

## Follow-Up Workflows

- PRD Draft
- Strategy Memo
- Metrics Framework
