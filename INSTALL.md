# Install

This OS is designed to run in any AI coder that can read and edit a local workspace.

## Requirements

- A local copy of this repository.
- An AI coding/runtime environment such as Codex, Claude Code, Cursor, or Antigravity.
- No API keys are required for the base OS.

## Setup

1. Place the repository on your machine.
2. Open the repository folder in your AI coder.
3. Choose the matching adapter using `docs/setup/runtime-selection.md`.
4. Follow that adapter's setup notes.
5. Start by filling the core context files in `core/context-library/base/`.
6. Choose workflows using `core/workflows/workflow-routing.md`.
7. For AI features, use `docs/setup/governance-install.md` before launch readiness.
8. Validate the install with `docs/setup/validation.md`.
9. Review `examples/README.md` to see a fictional filled OS.
10. If distributing the OS, use `RELEASE.md`.

For the guided first run, use `FIRST_SESSION.md`.

## First Context Files To Fill

Start with:

- `core/context-library/base/voice-guide.md`
- `core/context-library/base/business-info.md`
- `core/context-library/base/product-context.md`
- `core/context-library/base/user-context.md`
- `core/context-library/base/strategy-priorities.md`
- `core/context-library/base/stakeholders.md`

The OS works with partial context, but output quality improves as these files become specific.

## First Workflow To Run

After the first context files are filled, run:

```text
core/workflows/product/prd-draft.md
```

Then review it with:

```text
core/workflows/product/prd-review-panel.md
```

If the artifact includes AI behavior, generated output, agentic workflows, or high-risk automation, run:

```text
core/workflows/governance/governance-review.md
```

## Local Privacy

Generated artifacts should go in `outputs/`.

Private credentials, local experiments, and machine-specific files should go in `.local/`. That folder is ignored by git.

## Verify Setup

Run:

```text
python3 tools/validators/pm_os_validate.py
```

Then use `SETUP_CHECKLIST.md` to confirm the OS is installed and producing useful work.

## Learn From Examples

Use:

```text
examples/fictional-company/
examples/fictional-ai-feature/
```

The examples are fictional. Use them to understand structure and quality expectations.

## Build A Release

If you want to share a clean package, run:

```text
python3 tools/release/build_release.py
```

The release package is written to `dist/`.
