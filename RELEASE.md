# Release Guide

Use this guide when preparing a distributable AI-Native Product Manager OS package.

## Release Command

Run from the repository root:

```text
python3 tools/release/build_release.py
```

The script:

- Reads `VERSION`.
- Runs `tools/validators/pm_os_validate.py`.
- Checks adapter files are synced to `core/workflows/`.
- Builds a zip file in `dist/`.
- Excludes local, private, generated, dependency, and build-output files.
- Writes a release manifest next to the zip file.

## Package Contents

The release package should include:

- Root onboarding docs.
- `core/`.
- `adapters/`.
- `docs/`.
- `examples/`.
- `tools/`.
- `outputs/README.md` and `.gitkeep` placeholders.

The package should not include:

- `.local/`.
- `.git/`.
- `dist/`.
- Dependency folders.
- Environment files.
- Generated user outputs.
- Credentials or local-only files.

## Release Rule

If validation fails, do not ship the package.
