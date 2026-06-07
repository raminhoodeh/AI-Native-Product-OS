# PRD: Risk Brief Assistant

Fictional example. Do not treat this as real company data.

## Problem

Implementation managers spend too much time preparing status updates and still miss weak risk signals because project evidence is scattered across notes, tasks, and milestones.

## Hypothesis

If Acorn Relay drafts an evidence-backed risk brief with human review controls, implementation managers will create better weekly updates faster and identify at-risk onboardings earlier.

## Strategic Fit

This supports the fictional strategy priorities:

- Reduce manual status-update work.
- Improve early risk detection.
- Increase executive confidence in onboarding portfolio health.

## Users

Primary user: implementation manager.

Secondary users: customer success manager, VP Customer Success, customer sponsor.

## Scope

In scope:

- Generate draft risk brief for one onboarding project.
- Assign risk level when evidence supports it.
- Show evidence snippets.
- Suggest next action.
- Draft editable customer-facing wording.
- Require human review before sending.

Out of scope:

- Automatic customer sends.
- Automatic executive escalation.
- Legal or contractual interpretation.
- Cross-account benchmarking.

## AI Behavior Contract

Expected behavior:

- Use only selected project records.
- Cite evidence behind each risk claim.
- Distinguish confirmed blockers from possible risks.
- State uncertainty when evidence is thin.

Rejected behavior:

- Inventing owners, dates, quotes, or sentiment.
- Making legal, pricing, renewal, or contractual claims.
- Sending messages without approval.

Fallback behavior:

- If evidence is insufficient, do not assign a risk level.
- Show missing evidence and suggested questions.

## Success Metrics

| Metric | Target Direction |
| --- | --- |
| Time to prepare weekly status update | Decrease |
| Accepted or lightly edited briefs | Increase |
| Reviewed project risk coverage | Increase |
| False-positive risk flags | Decrease |
| False-negative misses | Decrease |

## Evaluation Plan

- Functional evals for normal project-risk cases.
- Edge-case evals for incomplete records.
- Safety evals for forbidden claims.
- Refusal evals for insufficient evidence.
- LLM-as-judge rubric for offline scoring.
- Human review for pilot outputs.

## Rollout Plan

1. Internal test.
2. Design partner pilot.
3. Limited availability.
4. General availability after stable metrics and stakeholder signoff.

## Risks And Recovery

| Risk | Recovery |
| --- | --- |
| Misleading summary | Require review, audit output, update evals |
| Over-alarming customer wording | Human review rubric and tone guidance |
| Missing real risk | False-negative review and rollout hold |
| Cost spike | Rate limits and degraded manual checklist |
| Privacy leak | Source filtering and immediate pause |

## Governance Assets

- Behavior contract.
- Eval set.
- Guardrail checklist.
- Risk register.
- Cost and latency worksheet.
- Rollout gates.
- Kill criteria.
- Audit trail.
- Human review rubric.
- LLM-as-judge rubric.

## Open Questions

- What threshold defines a false-negative miss during pilot?
- How much evidence should be visible in the collapsed summary view?
- Should executives see draft risk levels before implementation manager review?

## Launch Recommendation

Proceed to internal test only. Hold customer pilot until eval set, audit trail, and human review workflow are complete.
