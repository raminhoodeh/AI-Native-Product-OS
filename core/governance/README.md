# Governance

Governance is the layer that turns AI demos into product-ready systems.

Use these assets when a feature includes probabilistic behavior, user-facing generated output, agentic action, high-risk automation, or meaningful cost and latency exposure.

## Assets

| Asset | Use When |
| --- | --- |
| `ai-behavior-contract.md` | Define expected, rejected, and constrained AI behavior |
| `eval-set-template.md` | Create functional, edge-case, safety, refusal, and regression evals |
| `llm-as-judge-template.md` | Score non-deterministic outputs with a structured rubric |
| `risk-register.md` | Track content, behavioral, economic, privacy, compliance, operational, and product risks |
| `guardrail-checklist.md` | Define input, output, usage, refusal, and fallback guardrails |
| `cost-latency-worksheet.md` | Estimate latency, cost per request, caps, and degraded modes |
| `rollout-gates.md` | Define measurable gates from internal test to GA |
| `audit-trail.md` | Define logging, traceability, retention, and incident review requirements |
| `kill-criteria.md` | Define when to pause, roll back, disable, or redesign |
| `human-review-rubric.md` | Review outputs, borderline cases, model changes, and incidents |

## Minimum For AI Features

Before exposing an AI feature to real users, create or reference:

- AI behavior contract.
- Eval set.
- Guardrail checklist.
- Risk register.
- Cost and latency worksheet.
- Rollout gates.
- Kill criteria.

For higher-risk features, also define:

- Audit trail.
- Human review rubric.
- LLM-as-judge rubric.

## Workflow

Use `core/workflows/governance/governance-review.md` to review whether the governance layer is ready.

## Principle

Ship what you can measure. Hold what you cannot.
