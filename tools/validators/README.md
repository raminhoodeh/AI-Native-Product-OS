# Validators

Use validators to check whether the OS is installable, portable, and safe to distribute.

## Install Validator

Run from the repository root:

```text
python3 tools/validators/pm_os_validate.py
```

The validator checks:

- Required root files and folders exist.
- The 11 base context files exist.
- Runtime adapter files exist and point back to `core/`.
- Adapter files are in sync with `core/workflows/`.
- Workflow files exist, include required frontmatter, and follow the workflow schema headings.
- Governance assets exist and are referenced by setup, PRD, launch, and review workflows.
- Fictional examples exist and are clearly labeled fictional.
- Output folders keep `.gitkeep` placeholders.
- Markdown links point to existing local files.
- Common credential, secret, and local-machine path patterns are absent outside ignored local folders.
- `.gitignore` protects local work, credentials, dependencies, and generated output.
- Release metadata and packaging files exist.

## Expected Surface

See `tools/validators/required-files.md`.

## Interpretation

- `ERROR` means the repository should not be treated as distributable until fixed.
- `WARN` means the OS can still work, but an expected placeholder or adapter detail may be missing.
