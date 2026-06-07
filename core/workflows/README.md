# Workflows

This folder contains runtime-neutral workflow definitions for the AI-Native Product Manager OS.

Adapters translate these workflows into runtime-specific commands, prompts, rules, or skills. The workflow logic should live here first.

## Workflow Categories

| Category | Folder | Purpose |
| --- | --- | --- |
| Context | `context/` | Install and maintain the user's context layer |
| Product | `product/` | PRDs, review panels, prototypes, launch work |
| Research | `research/` | Interviews and synthesis |
| Strategy | `strategy/` | Strategy, roadmaps, decisions |
| Communication | `communication/` | Stakeholder updates and messages |
| Metrics | `metrics/` | Metrics, impact, experiments |
| Execution | `execution/` | Meeting notes and launch readiness |
| Governance | `governance/` | AI behavior, evals, guardrails, rollout gates |

## Core Workflow Set

Start with these universal workflows:

- `context/voice-guide-drafter.md`
- `context/business-context-drafter.md`
- `research/user-research-synthesis.md`
- `research/interview-guide.md`
- `product/prd-draft.md`
- `product/prd-review-panel.md`
- `product/spec-to-prototype.md`
- `strategy/strategy-memo.md`
- `strategy/roadmap-update.md`
- `strategy/decision-log.md`
- `communication/stakeholder-update.md`
- `metrics/impact-sizing.md`
- `metrics/metrics-framework.md`
- `execution/meeting-notes.md`
- `execution/launch-checklist.md`
- `governance/governance-review.md`

## Required Metadata

Every workflow file should follow `workflow-schema.md`.

Minimum required sections:

- Purpose
- Best For
- Inputs
- Context To Read
- Steps
- Output
- Quality Checklist
- Follow-Up Workflows

## Rule

Keep workflow definitions universal. Do not include runtime-specific commands, private company data, credentials, or local machine paths.
