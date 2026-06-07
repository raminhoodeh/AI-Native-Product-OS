# Cost And Latency Worksheet: Risk Brief Assistant

Fictional example. Do not treat this as real company data.

## Expected Use

- 10-30 briefs per implementation manager per week.
- Highest usage before weekly customer status reviews.
- Portfolio review may trigger batch generation.

## Latency Targets

| Action | Target |
| --- | --- |
| Single brief generation | Under 8 seconds median |
| Regenerate after edit | Under 6 seconds median |
| Batch portfolio preview | Asynchronous with progress state |

## Cost Controls

- Cap brief regeneration attempts per project per hour.
- Cache source summaries for unchanged project records.
- Use smaller context windows for low-complexity projects.
- Alert if cost per active account exceeds approved monthly threshold.

## Degraded Mode

If model latency or cost cap is exceeded:

- Show manual risk checklist.
- Preserve access to source notes and tasks.
- Disable batch generation until usage returns under cap.
