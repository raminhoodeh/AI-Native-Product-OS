# Cost And Latency Worksheet

## Purpose

Make AI feature economics and performance explicit before launch.

## Feature

- Feature name:
- Owner:
- Expected launch date:
- Expected traffic:
- Model or provider:

## Latency Budget

| Metric | Target | Hard Limit | Current Estimate | Notes |
| --- | --- | --- | --- | --- |
| P50 latency |  |  |  |  |
| P95 latency |  |  |  |  |
| Timeout |  |  |  |  |
| Fallback response time |  |  |  |  |

## Cost Model

| Input | Estimate | Notes |
| --- | --- | --- |
| Calls per user per day |  |  |
| Average input tokens |  |  |
| Average output tokens |  |  |
| Tool calls per request |  |  |
| Cost per request |  |  |
| Daily cost at expected traffic |  |  |
| Daily cost at 10x spike |  |  |

## Cost Controls

- Per-user cap:
- Per-account cap:
- Daily feature cap:
- Tool-call cap:
- Cache strategy:
- Degraded mode:

## Launch Decision

- Cost acceptable: Yes / No
- Latency acceptable: Yes / No
- Required optimization before launch:
- Monitoring owner:

## Quality Checklist

- [ ] P50 and P95 latency targets are defined.
- [ ] Cost per request is estimated.
- [ ] Spike scenario is estimated.
- [ ] Cost caps are defined.
- [ ] Degraded mode is defined.
