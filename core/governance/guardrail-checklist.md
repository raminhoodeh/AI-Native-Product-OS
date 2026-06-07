# Guardrail Checklist

## Purpose

Define the product and system guardrails required before exposing AI behavior to users.

## Input Guardrails

- [ ] Validate required fields.
- [ ] Detect unsupported intent.
- [ ] Detect unsafe or abusive input.
- [ ] Detect prompt injection or instruction override attempts.
- [ ] Check user permission and account scope.
- [ ] Limit input size.
- [ ] Strip or protect sensitive data when needed.

## Output Guardrails

- [ ] Check output against behavior contract.
- [ ] Filter unsafe or policy-violating output.
- [ ] Detect unsupported claims or missing citations when required.
- [ ] Prevent sensitive data leakage.
- [ ] Enforce brand and tone constraints when required.
- [ ] Enforce structured output format when required.
- [ ] Route low-confidence outputs to human review or fallback.

## Usage Guardrails

- [ ] Per-user rate limit.
- [ ] Per-account rate limit.
- [ ] Daily or monthly cost cap.
- [ ] Abuse monitoring.
- [ ] Tool-call limits.
- [ ] Timeout limits.

## Refusal Layer

Define what the AI should refuse:

- Out-of-scope requests:
- Unsafe requests:
- Privacy-violating requests:
- Destructive requests:
- Requests requiring human approval:

## Fallbacks

- Timeout fallback:
- Model outage fallback:
- Guardrail trip fallback:
- Cost cap fallback:
- Low confidence fallback:

## Quality Checklist

- [ ] Input, output, and usage guardrails are covered.
- [ ] Refusal behavior is clear and user-friendly.
- [ ] Fallbacks are defined.
- [ ] Guardrail trips are logged.
- [ ] Guardrails match the feature risk level.
