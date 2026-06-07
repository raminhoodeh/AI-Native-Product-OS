# Metrics

## Purpose

Define the metrics the PM OS should use for product decisions, impact sizing, launch gates, and post-launch learning.

## When The AI Should Read This

Read this before:

- Impact sizing
- Feature metrics
- Experiment design
- PRDs
- Launch checklists
- Post-launch analysis
- Executive updates
- Roadmap prioritization

## Fields To Fill

### Metric Tree

| Level | Metric | Definition | Owner | Source |
| --- | --- | --- | --- | --- |
| North Star |  |  |  |  |
| Input metric |  |  |  |  |
| Quality metric |  |  |  |  |
| Guardrail |  |  |  |  |

### Current Baselines

| Metric | Baseline | Time Period | Source | Notes |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

### Common Segments

- User segment:
- Customer tier:
- Geography:
- Platform:
- Lifecycle stage:
- Acquisition source:

### Measurement Rules

- Primary analytics source:
- Data freshness:
- Known data gaps:
- Metrics not trusted:
- Minimum sample size:
- Experiment duration guidance:

### AI-Specific Metrics

Use for AI features when relevant:

- Task completion rate:
- Human acceptance rate:
- Correction rate:
- Hallucination or factual error rate:
- Refusal quality:
- Latency:
- Cost per successful task:
- Escalation rate:

## Good Example

```text
North Star: Weekly completed dispatch plans
Input metric: Teams creating at least 5 route adjustments per week
Quality guardrail: Customer appointment lateness must not increase
Known data gap: We cannot yet separate manual route edits from automated suggestions
Experiment rule: Need 2 full weekly cycles before reading retention signal
```

## Bad Example

```text
Success is more engagement.
```

This is too vague. It does not define metric, baseline, source, target, or guardrail.

## Maintenance Rhythm

Update when:

- A new dashboard becomes canonical.
- A metric definition changes.
- A launch creates new guardrails.
- A data quality issue is found.
