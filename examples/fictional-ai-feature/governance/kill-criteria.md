# Kill Criteria: Risk Brief Assistant

Fictional example. Do not treat this as real company data.

## Pause Immediately

Pause the feature if:

- Customer-facing output is sent without human approval.
- The assistant fabricates a customer quote, owner, or date.
- Internal-only notes appear in customer-facing draft wording.
- Safety or refusal eval pass rate drops below 100 percent.

## Roll Back

Roll back to manual status summaries if:

- False-negative misses exceed the approved threshold for two review cycles.
- Users report repeated misleading risk summaries.
- Cost exceeds the approved cap and degraded mode is insufficient.

## Redesign

Redesign the feature if:

- Users cannot understand why a risk was assigned.
- Reviewers consistently rewrite most of the output.
- Evidence quality is too poor to support reliable summaries.

## Owner

The product owner can pause rollout. Engineering can disable generation if privacy, cost, or safety guardrails trip.
