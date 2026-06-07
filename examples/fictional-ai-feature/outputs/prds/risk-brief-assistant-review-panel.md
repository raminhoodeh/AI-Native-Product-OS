# PRD Review Panel: Risk Brief Assistant

Fictional example. Do not treat this as real company data.

## Summary

The PRD is directionally strong because it connects the feature to a real workflow, defines rejected AI behavior, and keeps customer-facing communication under human control. The biggest gaps are threshold definitions, evidence display design, and operational ownership for false-negative misses.

## Engineering Review

Blockers:

- Source filtering needs to distinguish internal-only notes from customer-safe evidence.
- Audit logging fields must be defined before pilot.

Suggestions:

- Start with on-demand generation before batch portfolio generation.
- Cache unchanged project summaries to reduce cost.

## Design Review

Blockers:

- Evidence snippets need a clear interaction model.
- The review state must be visible near customer-facing draft text.

Suggestions:

- Show risk level, confidence, evidence count, and editable summary in one workflow.
- Provide an insufficient-evidence state instead of an empty generated result.

## Executive Review

Blockers:

- Pilot success thresholds are not yet concrete enough.

Suggestions:

- Tie launch to time saved, accepted summaries, and reduced late risk discovery.
- Avoid automatic executive alerts until risk quality is proven.

## Legal Review

Blockers:

- The assistant must not make legal, contractual, renewal, or pricing claims.
- Human approval and audit trail are required before any customer-facing send.

Suggestions:

- Add forbidden-claim evals.
- Add source retention and incident review policy.

## User Research Review

Blockers:

- Need baseline data on manual status-update time.
- Need interviews on user trust in AI-assigned risk levels.

Suggestions:

- Test whether users prefer "high risk" labels or more specific risk reasons.

## Customer Voice Review

Blockers:

- Customer-facing wording must avoid sounding accusatory or alarmist.

Suggestions:

- Let implementation managers tune tone before sending.
- Make owner and next step clear.

## Skeptic Review

Blockers:

- The feature may create false confidence if source data is weak.

Suggestions:

- Be aggressive about insufficient-evidence states.
- Do not hide missing data behind polished language.

## Recommendation

Proceed with conditions:

- Complete governance assets.
- Define pilot thresholds.
- Test evidence display.
- Confirm audit trail.
