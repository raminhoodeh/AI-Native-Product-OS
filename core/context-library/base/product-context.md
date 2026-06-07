# Product Context

## Purpose

Explain what the product does, how it works, where users experience value, and what constraints shape product decisions.

## When The AI Should Read This

Read this before:

- PRDs
- Design reviews
- Spec-to-prototype work
- Customer journey maps
- Product strategy
- Feature metrics
- Roadmap updates
- Technical tradeoff discussions

## Fields To Fill

### Product Summary

- Product name:
- One-line description:
- Core job-to-be-done:
- Primary user:
- Primary workflow:
- Key surfaces:

### Current Product Capabilities

| Capability | User Value | Current Maturity | Known Issues |
| --- | --- | --- | --- |
|  |  |  |  |

### User Journey

1. Entry point:
2. Setup moment:
3. First value moment:
4. Habit loop:
5. Expansion or retention moment:

### Product Constraints

- Technical constraints:
- Data constraints:
- Design-system constraints:
- Support constraints:
- Legal or compliance constraints:
- Operational constraints:

### Current Product Bets

- Bet 1:
- Bet 2:
- Bet 3:

### Non-Goals

- We are not building:
- We are intentionally avoiding:
- We will revisit later:

## Good Example

```text
Product: AtlasOps Dispatch Console
Core JTBD: When a dispatcher has too many field jobs changing at once, they want to rebalance routes quickly so appointments stay on time.
First value moment: Dispatcher imports jobs and sees a cleaner route plan in under 10 minutes.
Known constraint: Route optimization must preserve technician skill matching and customer appointment windows.
Non-goal: We are not replacing technician payroll or HR workflows.
```

## Bad Example

```text
The product helps teams manage work.
```

This does not give the AI enough detail to make product-specific decisions.

## Maintenance Rhythm

Update when:

- A major feature ships.
- A workflow changes.
- A constraint becomes more or less important.
- The product expands to a new user type.
