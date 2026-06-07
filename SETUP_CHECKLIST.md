# Setup Checklist

Use this checklist to verify the AI-Native Product Manager OS is installed correctly.

## Repository

- [ ] The repository opens in your AI coder.
- [ ] `README.md` is visible.
- [ ] `OS_MANIFEST.md` is visible.
- [ ] `core/` is visible.
- [ ] `adapters/` is visible.
- [ ] `outputs/` is visible.

## Runtime Adapter

- [ ] You picked one runtime adapter.
- [ ] Codex users read `adapters/codex/AGENTS.md`.
- [ ] Claude Code users read `adapters/claude-code/CLAUDE.md`.
- [ ] Cursor users read `adapters/cursor/.cursorrules`.
- [ ] Antigravity users read `adapters/antigravity/operating-instructions.md`.
- [ ] The runtime understands that `core/` is the source of truth.

## Minimum Context

Fill these first:

- [ ] `core/context-library/base/voice-guide.md`
- [ ] `core/context-library/base/business-info.md`
- [ ] `core/context-library/base/product-context.md`
- [ ] `core/context-library/base/user-context.md`
- [ ] `core/context-library/base/strategy-priorities.md`

Then fill as needed:

- [ ] `core/context-library/base/stakeholders.md`
- [ ] `core/context-library/base/metrics.md`
- [ ] `core/context-library/base/design-system.md`
- [ ] `core/context-library/base/meetings.md`
- [ ] `core/context-library/base/decision-log.md`
- [ ] `core/context-library/base/career-impact-log.md`

## First Workflow

- [ ] You ran `core/workflows/product/prd-draft.md`.
- [ ] A PRD was written to `outputs/prds/`.
- [ ] The PRD used context from the base context library.
- [ ] Missing assumptions were stated clearly.

## First Review

- [ ] You ran `core/workflows/product/prd-review-panel.md`.
- [ ] A review was written to `outputs/prds/`.
- [ ] The review included multiple perspectives.
- [ ] Blockers were separated from suggestions.

## AI Governance

For AI features or high-risk automation:

- [ ] `core/governance/ai-behavior-contract.md` is filled or referenced.
- [ ] `core/governance/eval-set-template.md` is filled or referenced.
- [ ] `core/governance/guardrail-checklist.md` is filled or referenced.
- [ ] `core/governance/risk-register.md` is filled or referenced.
- [ ] `core/governance/cost-latency-worksheet.md` is filled or referenced.
- [ ] `core/governance/rollout-gates.md` is filled or referenced.
- [ ] `core/governance/kill-criteria.md` is filled or referenced.
- [ ] `core/workflows/governance/governance-review.md` has been run before launch readiness.

## Privacy

- [ ] Private generated work is in `outputs/`.
- [ ] Credentials or local-only files are in `.local/`.
- [ ] No credentials were added to `core/`, `adapters/`, `docs/`, `examples/`, or `tools/`.
- [ ] No private company data was added to the distributable OS unless this is a private local install.

## Validation

- [ ] You ran `python3 tools/generators/generate_adapters.py --check`.
- [ ] You ran `python3 tools/validators/pm_os_validate.py`.
- [ ] The validator returned `PM OS validation passed.`
- [ ] Any `ERROR` findings were fixed before sharing the OS.

## Examples

- [ ] You reviewed `examples/fictional-company/` if you need a filled context reference.
- [ ] You reviewed `examples/fictional-ai-feature/` if you need an AI feature governance reference.
- [ ] You understand examples are fictional and should not be copied as real company context.

## Release Readiness

For distribution:

- [ ] `VERSION` is current.
- [ ] `CHANGELOG.md` includes the current version.
- [ ] `RELEASE.md` has been followed.
- [ ] `docs/maintenance/privacy-review.md` has been completed.
- [ ] Adapter files are synced with `core/workflows/`.
- [ ] `python3 tools/release/build_release.py` creates a package in `dist/`.

## Installation Complete

The OS is installed when:

- [ ] The AI coder can choose workflows using `core/workflows/workflow-routing.md`.
- [ ] The AI coder can read relevant context from `core/context-library/base/`.
- [ ] At least one useful artifact exists in `outputs/`.
- [ ] You have updated context once based on what the first workflow missed.
- [ ] AI features can be measured, gated, reviewed, and rolled back before real-user exposure.
- [ ] The repository passes validation.
- [ ] Fictional examples are available as implementation references.
- [ ] A clean release package can be built when needed.
