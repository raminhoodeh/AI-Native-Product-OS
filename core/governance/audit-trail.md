# Audit Trail

## Purpose

Define what should be logged for AI features so teams can debug, investigate incidents, measure quality, and support users.

## Event Metadata

Log when appropriate:

| Field | Required | Notes |
| --- | --- | --- |
| Event ID | Yes | Unique ID |
| Timestamp | Yes |  |
| User or account ID | Yes | Respect privacy policy |
| Feature | Yes |  |
| Model or provider | Yes |  |
| Model version | Yes |  |
| Prompt or instruction version | Yes |  |
| Input summary | Yes | Avoid storing sensitive raw data unless required |
| Output summary | Yes | Avoid storing sensitive raw data unless required |
| Tool calls | If used |  |
| Latency | Yes |  |
| Cost | If available |  |
| Guardrail hits | Yes |  |
| Refusal reason | If refused |  |
| User feedback | If available |  |

## Retention

- Hot retention:
- Cold retention:
- Deletion policy:
- User deletion handling:
- Access control:

## Incident Review

For incidents, capture:

- What happened:
- Who was affected:
- Input category:
- Output category:
- Guardrail behavior:
- Detection path:
- Fix:
- Regression eval added:

## Quality Checklist

- [ ] Logs are useful for debugging.
- [ ] Logs respect privacy and retention rules.
- [ ] Prompt, model, and tool versions are traceable.
- [ ] Guardrail hits are logged.
- [ ] Incidents produce regression evals.
