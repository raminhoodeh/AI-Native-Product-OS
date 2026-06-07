# Quickstart

Use this path for the first 30 minutes.

## 1. Pick Your Runtime

Use `docs/setup/runtime-selection.md`, then open the adapter for your AI coder:

- Codex: `adapters/codex/`
- Claude Code: `adapters/claude-code/`
- Cursor: `adapters/cursor/`
- Antigravity: `adapters/antigravity/`

## 2. Load The Core Context

Ask your AI coder to inspect:

```text
README.md
OS_MANIFEST.md
core/context-library/base/
core/workflows/workflow-routing.md
core/templates/base/
core/review-panels/personas/
```

## 3. Fill The Minimum Context

Create or update these files:

- `core/context-library/base/voice-guide.md`
- `core/context-library/base/business-info.md`
- `core/context-library/base/product-context.md`
- `core/context-library/base/user-context.md`
- `core/context-library/base/strategy-priorities.md`

## 4. Run The First Workflow

Use `core/workflows/product/prd-draft.md` to draft a short PRD for one real feature or product improvement.

Expected output path:

```text
outputs/prds/
```

## 5. Run A Review Panel

Use `core/workflows/product/prd-review-panel.md` to review the PRD from these perspectives:

- Engineering
- Design
- Executive
- Legal
- User research
- Customer voice
- Skeptic

## 6. Iterate The Context

After the first artifact, ask:

```text
What context was missing, unclear, or too generic?
```

Update the relevant context files before running the next workflow.

## 7. For AI Features, Run Governance

If the first artifact includes AI behavior, generated output, or high-risk automation, run:

```text
core/workflows/governance/governance-review.md
```

Use `docs/setup/governance-install.md` for the minimum governance kit.

## 8. Validate The OS

Run:

```text
python3 tools/validators/pm_os_validate.py
```

Use `docs/setup/validation.md` for the full validation guide.

## 9. Review Examples

Use `examples/README.md` to inspect:

- A fictional filled context library.
- A fictional AI feature PRD.
- A fictional review panel.
- Fictional governance assets.
- A fictional governance review.

## 10. Build A Release Package

When distributing the OS, run:

```text
python3 tools/release/build_release.py
```

Use `RELEASE.md` for the release process.

## Full First Session

For a guided setup from blank install to first reviewed artifact, use `FIRST_SESSION.md`.
