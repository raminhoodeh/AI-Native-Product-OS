---
id: prd-draft
title: PRD Draft
category: product
primary_output: outputs/prds/<feature-name>-prd.md
requires_tools: none
status: ready
---

# PRD Draft

## Purpose

Create a concise, decision-ready product requirements document grounded in user evidence, strategy, metrics, constraints, and rollout thinking.

## Best For

- New feature proposals.
- Planning review.
- Cross-functional kickoff.
- AI feature behavior specification.
- Turning rough ideas into product artifacts.

## Inputs

- Required: Feature idea, problem, or rough brief.
- Optional: Target user, hypothesis, evidence, stage, timeline, known constraints.
- Optional for AI features: example inputs, expected outputs, rejection criteria, latency or cost constraints.

## Context To Read

Read when relevant:

- `core/context-library/base/business-info.md`
- `core/context-library/base/product-context.md`
- `core/context-library/base/user-context.md`
- `core/context-library/base/strategy-priorities.md`
- `core/context-library/base/metrics.md`
- `core/context-library/base/design-system.md`
- `core/context-library/base/stakeholders.md`
- `core/context-library/base/decision-log.md`
- `core/templates/base/prd-template.md`
- `core/governance/ai-behavior-contract.md`
- `core/governance/eval-set-template.md`
- `core/governance/guardrail-checklist.md`
- `core/governance/kill-criteria.md`

## Steps

1. Summarize what is already known from the user's request.
2. Ask only for missing information that changes scope, risk, or decision quality.
3. Define the problem and hypothesis.
4. Connect the work to strategy and user evidence.
5. Define scope, non-goals, and accepted tradeoffs.
6. Define success metrics, guardrails, and kill criteria.
7. For AI features, add expected behavior examples, rejected behavior examples, constraints, guardrails, fallback behavior, and eval plan.
8. Define rollout, owners, open questions, and next milestones.
9. For AI features, reference missing governance assets rather than pretending they are complete.
10. Keep the first draft as short as the stage allows.

## Output

Write the result to:

```text
outputs/prds/<feature-name>-prd.md
```

The output should include:

- Problem and hypothesis.
- Strategic fit.
- Scope and non-goals.
- Solution or AI behavior contract.
- Success metrics and evaluation.
- Rollout plan.
- Risks and recovery.
- Governance asset checklist for AI features.
- Owners and next steps.

## Quality Checklist

- [ ] Problem is specific and user-centered.
- [ ] Hypothesis is testable.
- [ ] Strategy fit is explicit.
- [ ] Non-goals are clear.
- [ ] Metrics include primary metric and guardrails.
- [ ] AI behavior is specified if relevant.
- [ ] Expected and rejected AI behavior are both specified when relevant.
- [ ] Eval, guardrail, fallback, and kill criteria are included when relevant.
- [ ] Rollout and kill criteria are concrete.
- [ ] Open questions have owners when possible.

## Follow-Up Workflows

- PRD Review Panel
- Metrics Framework
- Impact Sizing
- Governance Review
- Spec To Prototype
