# Decision Log

## Purpose

Record important product decisions so the OS can explain why choices were made and avoid reopening settled debates without new evidence.

## When The AI Should Read This

Read this before:

- Decision docs
- PRDs
- Strategy memos
- Roadmap updates
- Stakeholder updates
- Tradeoff analysis
- Retrospectives

## Fields To Fill

### Decision Entry

```text
Decision:
Date:
Owner:
Status: Proposed / Decided / Reversed / Superseded

Context:

Options considered:
1. 
2. 
3. 

Decision:

Rationale:

Risks accepted:

What would change our mind:

Follow-up:
```

### Decision Index

| Date | Decision | Owner | Status | Related Artifacts |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## Good Example

```text
Decision: Start with human-approved AI route suggestions instead of full automation
Date: 2026-06-04
Rationale: Users want speed, but dispatch errors are costly and trust is not established yet
Risks accepted: Slower workflow in v1
What would change our mind: Acceptance rate above 80 percent for 4 weeks with low correction rate
```

## Bad Example

```text
We decided to do the safer version.
```

This does not preserve context, alternatives, or the condition for revisiting.

## Maintenance Rhythm

Update whenever:

- A roadmap tradeoff is resolved.
- A feature scope changes meaningfully.
- A stakeholder decision affects product direction.
- A prior decision is reversed.
