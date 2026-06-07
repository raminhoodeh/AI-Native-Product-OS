# OS Manifest

This file defines what belongs in the universal AI-Native Product Manager OS.

## Purpose

The OS helps product managers operate through a repeatable AI-native loop:

```text
Talk -> Decide -> Build -> Observe -> Iterate
```

It provides reusable context, workflows, templates, governance assets, and runtime adapters.

## Architecture

| Area | Purpose |
| --- | --- |
| `core/context-library/` | User-owned context for company, product, users, strategy, metrics, stakeholders, and voice |
| `core/templates/` | Reusable product artifact templates |
| `core/workflows/` | Runtime-neutral workflow definitions |
| `core/governance/` | Evals, guardrails, rollout gates, risk templates, and review rubrics |
| `core/review-panels/` | Reviewer personas and multi-perspective critique patterns |
| `core/output-schemas/` | Expected structures for generated artifacts |
| `adapters/` | Runtime-specific instructions maintained from or mapped to the core OS |
| `docs/` | Course mapping, concepts, setup, and maintenance guidance |
| `examples/` | Fictional examples only |
| `tools/` | Validators, generators, and release tooling |
| `outputs/` | Local generated artifacts, ignored by default |
| `dist/` | Local release packages, ignored by default |

## Core Context Files

The base context library contains the 11 canonical files for a universal install:

- `voice-guide.md`
- `business-info.md`
- `product-context.md`
- `user-context.md`
- `strategy-priorities.md`
- `stakeholders.md`
- `metrics.md`
- `meetings.md`
- `design-system.md`
- `decision-log.md`
- `career-impact-log.md`

## Core Workflow Files

The universal workflow source of truth lives in `core/workflows/`.

Use:

- `core/workflows/README.md` for the workflow index.
- `core/workflows/workflow-schema.md` for required workflow structure.
- `core/workflows/workflow-routing.md` for intent-to-workflow routing.

## Runtime Adapter Files

The runtime adapters are:

- Codex: `adapters/codex/AGENTS.md`
- Claude Code: `adapters/claude-code/CLAUDE.md` and `adapters/claude-code/.claude/skills/`
- Cursor: `adapters/cursor/.cursorrules`
- Antigravity: `adapters/antigravity/operating-instructions.md`

Use `adapters/adapter-map.md` for the full adapter map.

The adapter workflow index is:

- `adapters/workflow-index.md`

Regenerate adapter wrappers with:

```text
python3 tools/generators/generate_adapters.py
```

## Onboarding Files

The universal onboarding path is:

- `INSTALL.md`
- `docs/setup/runtime-selection.md`
- `FIRST_SESSION.md`
- `docs/setup/governance-install.md`
- `docs/setup/validation.md`
- `examples/README.md`
- `SETUP_CHECKLIST.md`
- `QUICKSTART.md`
- `RELEASE.md`

## Governance Assets

The governance layer lives in `core/governance/`.

The minimum AI feature kit is:

- `core/governance/ai-behavior-contract.md`
- `core/governance/eval-set-template.md`
- `core/governance/guardrail-checklist.md`
- `core/governance/risk-register.md`
- `core/governance/cost-latency-worksheet.md`
- `core/governance/rollout-gates.md`
- `core/governance/kill-criteria.md`

Use `docs/setup/governance-install.md` for setup guidance.

## Validation Tooling

The install validator lives at:

- `tools/validators/pm_os_validate.py`

Run it from the repository root:

```text
python3 tools/validators/pm_os_validate.py
```

Validation checks required files, workflow metadata, adapter coverage, governance references, markdown links, privacy patterns, and `.gitignore` protections.

## Generator Tooling

The adapter generator lives at:

- `tools/generators/generate_adapters.py`

Run:

```text
python3 tools/generators/generate_adapters.py
```

Check sync without writing:

```text
python3 tools/generators/generate_adapters.py --check
```

Adapter files should remain thin wrappers around `core/workflows/`.

## Release Tooling

Release metadata and packaging live in:

- `VERSION`
- `CHANGELOG.md`
- `RELEASE.md`
- `docs/maintenance/release-checklist.md`
- `docs/maintenance/privacy-review.md`
- `docs/maintenance/adapter-sync.md`
- `docs/maintenance/versioning.md`
- `tools/release/build_release.py`

Run:

```text
python3 tools/release/build_release.py
```

Release packages are written to `dist/`, which is ignored by git.

## Fictional Examples

The example layer lives in `examples/`.

Required example packs:

- `examples/fictional-company/`
- `examples/fictional-ai-feature/`

Examples must:

- Be clearly labeled fictional.
- Avoid real company, customer, credential, or internal data.
- Demonstrate the structure and expected quality of the OS.
- Include enough detail for a new user to understand how to fill their own context, PRD, review, and governance assets.

## Distribution Rules

- No real company data.
- No private credentials.
- No local machine paths.
- No generated dependency folders.
- No runtime-specific instructions in the universal core.
- No "current model" claims unless dated and clearly marked as historical.
- User work stays local unless the user explicitly chooses to publish it.

## Stage 10 Status

Stage 1 established repository boundaries and folder architecture. Stage 2 established the universal core context library. Stage 3 established runtime-neutral workflow definitions. Stage 4 established runtime adapters for Codex, Claude Code, Cursor, and Antigravity. Stage 5 established the install, runtime selection, first-session, and setup-checklist experience. Stage 6 established the governance layer for AI-native product work. Stage 7 established validation tooling for install health, privacy, portability, workflow metadata, governance coverage, and adapter coverage. Stage 8 established fictional examples for a filled context library and an AI feature lifecycle. Stage 9 established release metadata, maintenance docs, privacy review, and validated package building. Stage 10 establishes adapter generation and sync checks so runtime wrappers stay aligned with `core/workflows/`.
