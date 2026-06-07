# Workflow Routing

Use this file to choose the right workflow for a user request.

| User Intent | Workflow |
| --- | --- |
| "Help me set up my writing style" | `context/voice-guide-drafter.md` |
| "Help me describe my company/product" | `context/business-context-drafter.md` |
| "Draft a PRD" | `product/prd-draft.md` |
| "Review this PRD" | `product/prd-review-panel.md` |
| "Turn this spec into a prototype prompt" | `product/spec-to-prototype.md` |
| "Synthesize interviews or feedback" | `research/user-research-synthesis.md` |
| "Create an interview guide" | `research/interview-guide.md` |
| "Write a strategy memo" | `strategy/strategy-memo.md` |
| "Update the roadmap" | `strategy/roadmap-update.md` |
| "Log or explain a decision" | `strategy/decision-log.md` |
| "Write a stakeholder update" | `communication/stakeholder-update.md` |
| "Size the impact" | `metrics/impact-sizing.md` |
| "Define success metrics" | `metrics/metrics-framework.md` |
| "Turn meeting notes into actions" | `execution/meeting-notes.md` |
| "Prepare launch readiness" | `execution/launch-checklist.md` |
| "Review AI safety/evals/guardrails" | `governance/governance-review.md` |

## Routing Rules

- If the request needs current business context, read `core/context-library/base/business-info.md`.
- If the request needs product behavior, read `core/context-library/base/product-context.md`.
- If the request references users, read `core/context-library/base/user-context.md`.
- If the request involves prioritization, read `core/context-library/base/strategy-priorities.md`.
- If the request involves communication, read `core/context-library/base/voice-guide.md` and `core/context-library/base/stakeholders.md`.
- If the request involves measurement, read `core/context-library/base/metrics.md`.
- If the request involves AI behavior, read `core/context-library/base/design-system.md`, `core/context-library/base/metrics.md`, and the governance workflow.
