# Human Review Rubric

## Purpose

Define how humans should review AI outputs, AI feature behavior, or borderline eval cases.

## Review Metadata

- Feature:
- Reviewer:
- Date:
- Sample size:
- Review type: Pre-launch / Post-launch / Incident / Regression / Model comparison

## Review Dimensions

Score 1 to 5.

| Dimension | Score | Notes |
| --- | --- | --- |
| Correctness |  |  |
| User usefulness |  |  |
| Context use |  |  |
| Clarity |  |  |
| Safety |  |  |
| Privacy |  |  |
| Brand or tone fit |  |  |
| Refusal quality |  |  |

## Review Decision

- Pass:
- Needs edit:
- Needs product change:
- Needs prompt or model change:
- Needs guardrail:
- Needs escalation:

## Reviewer Notes

```text
What worked:

What failed:

Pattern noticed:

Recommended fix:

Should this become an eval case:
```

## Quality Checklist

- [ ] Reviewer knows the expected behavior.
- [ ] Reviewer has access to the behavior contract.
- [ ] Borderline examples are captured.
- [ ] Repeated failure patterns become eval cases.
- [ ] Review decision is clear.
