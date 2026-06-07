# Required Files

This file documents the required surface checked by `tools/validators/pm_os_validate.py`.

## Root

- `README.md`
- `INSTALL.md`
- `QUICKSTART.md`
- `FIRST_SESSION.md`
- `SETUP_CHECKLIST.md`
- `OS_MANIFEST.md`
- `CONTRIBUTING.md`
- `LICENSE.md`
- `VERSION`
- `CHANGELOG.md`
- `RELEASE.md`
- `.gitignore`

## Setup Docs

- `docs/setup/runtime-selection.md`
- `docs/setup/context-install.md`
- `docs/setup/governance-install.md`
- `docs/setup/validation.md`

## Validation

- `tools/validators/pm_os_validate.py`
- `tools/validators/README.md`
- `tools/validators/required-files.md`

## Generators

- `tools/generators/generate_adapters.py`
- `adapters/workflow-index.md`

## Release

- `tools/release/build_release.py`
- `docs/maintenance/release-checklist.md`
- `docs/maintenance/privacy-review.md`
- `docs/maintenance/adapter-sync.md`
- `docs/maintenance/versioning.md`

## Core Context

- `core/context-library/base/voice-guide.md`
- `core/context-library/base/business-info.md`
- `core/context-library/base/product-context.md`
- `core/context-library/base/user-context.md`
- `core/context-library/base/strategy-priorities.md`
- `core/context-library/base/stakeholders.md`
- `core/context-library/base/metrics.md`
- `core/context-library/base/meetings.md`
- `core/context-library/base/design-system.md`
- `core/context-library/base/decision-log.md`
- `core/context-library/base/career-impact-log.md`

## Governance

- `core/governance/ai-behavior-contract.md`
- `core/governance/eval-set-template.md`
- `core/governance/llm-as-judge-template.md`
- `core/governance/risk-register.md`
- `core/governance/guardrail-checklist.md`
- `core/governance/cost-latency-worksheet.md`
- `core/governance/rollout-gates.md`
- `core/governance/audit-trail.md`
- `core/governance/kill-criteria.md`
- `core/governance/human-review-rubric.md`

## Adapters

- `adapters/workflow-index.md`
- `adapters/codex/AGENTS.md`
- `adapters/claude-code/CLAUDE.md`
- `adapters/claude-code/.claude/skills/`
- `adapters/cursor/.cursorrules`
- `adapters/antigravity/operating-instructions.md`

## Fictional Examples

- `examples/fictional-company/README.md`
- `examples/fictional-company/context-library/base/`
- `examples/fictional-company/outputs/first-session-summary.md`
- `examples/fictional-ai-feature/README.md`
- `examples/fictional-ai-feature/feature-brief.md`
- `examples/fictional-ai-feature/governance/`
- `examples/fictional-ai-feature/outputs/prds/risk-brief-assistant-prd.md`
- `examples/fictional-ai-feature/outputs/prds/risk-brief-assistant-review-panel.md`
- `examples/fictional-ai-feature/outputs/analyses/risk-brief-assistant-governance-review.md`

## Rule

If a future stage changes the required OS surface, update this file and the validator together.
