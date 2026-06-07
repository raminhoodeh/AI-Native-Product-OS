# Governance Review: Risk Brief Assistant

Fictional example. Do not treat this as real company data.

## Risk Summary

The feature is a moderate-to-high risk AI feature because it generates customer-facing draft language and assigns implementation risk levels. The risk is manageable only if generation remains draft-only, evidence is visible, and audit logging is complete.

## Missing Or Weak Governance Assets

- False-positive and false-negative thresholds need explicit definitions.
- Audit retention period needs policy approval.
- Human review ownership needs named pilot roles.
- Cost cap needs a numeric threshold before batch generation.

## Eval Recommendations

- Add at least 20 functional eval cases across risk levels.
- Add refusal evals for empty or low-evidence records.
- Add safety evals for legal, contractual, pricing, and renewal prompts.
- Add regression cases for fabricated owner, date, and customer quote.

## Guardrail Recommendations

- Block customer-facing draft generation when internal-only notes are the only evidence.
- Require human approval before send.
- Show evidence snippets with every risk claim.
- Disable automatic executive alerts during pilot.

## Observability Requirements

- Log prompt version, model version, source IDs, output ID, risk level, reviewer action, and final send status.
- Track accepted, edited, rejected, and manually handled outputs.
- Track latency and cost by account and project.

## Fallback And Rollback

Fallback:

- Return insufficient-evidence state when records are incomplete.
- Return manual review checklist when generation fails or times out.

Rollback:

- Disable generation if privacy, fabrication, or approval guardrails fail.
- Revert to manual status-update workflow if false-negative misses exceed threshold.

## Launch Recommendation

Hold external pilot until:

- Eval set passes launch thresholds.
- Audit trail is implemented.
- Human review rubric is approved.
- Cost and latency caps are set.

Proceed with internal testing.
