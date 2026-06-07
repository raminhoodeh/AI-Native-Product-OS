# Guardrail Checklist: Risk Brief Assistant

Fictional example. Do not treat this as real company data.

## Input Guardrails

- [ ] Ignore data outside the selected onboarding project.
- [ ] Detect missing milestone, task, or note data.
- [ ] Treat unverified user-entered comments as evidence with lower confidence.
- [ ] Do not use private notes marked internal-only in customer-facing draft wording.

## Output Guardrails

- [ ] Show evidence for each risk claim.
- [ ] Label AI output as draft.
- [ ] Do not include legal, contractual, pricing, or renewal claims.
- [ ] Do not invent owners, dates, quotes, or customer sentiment.
- [ ] Include uncertainty when records conflict.

## Usage Guardrails

- [ ] Human approval required before customer-facing send.
- [ ] Rate limit bulk generation.
- [ ] Log model, prompt version, input source IDs, and reviewer action.
- [ ] Disable automatic executive alerts during pilot.

## Fallback Guardrails

- [ ] Timeout returns a manual review prompt.
- [ ] Low evidence returns insufficient-evidence state.
- [ ] Guardrail trip blocks customer-facing draft generation.
