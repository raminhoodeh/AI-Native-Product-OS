# Validation

Use validation to check whether the OS is still portable, private, and installable after changes.

## Run

From the repository root:

```text
python3 tools/validators/pm_os_validate.py
```

Expected success output:

```text
PM OS validation passed.
```

## What It Checks

- Required OS files and folders exist.
- Base context files exist.
- Workflow files follow the workflow schema.
- Adapter files exist for Codex, Claude Code, Cursor, and Antigravity.
- Adapter files are in sync with `core/workflows/`.
- Governance assets exist and are referenced from setup, PRD, launch, and review paths.
- Fictional examples exist and are clearly labeled fictional.
- Markdown links work on the distributable OS surface.
- Common secret, credential, and local path patterns are absent outside ignored local folders.
- `.gitignore` protects private local work and generated output.
- Release metadata and packaging files exist.

## When To Run

Run the validator:

- After editing `core/`.
- After editing `adapters/`.
- After editing setup docs.
- Before sharing the OS with another user.
- Before opening a pull request.

For a distributable package, run `python3 tools/release/build_release.py` after validation.

## Rule

If validation fails, fix the OS surface before adding new content.
