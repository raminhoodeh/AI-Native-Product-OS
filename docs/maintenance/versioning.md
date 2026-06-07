# Versioning

Use simple semantic versions for distributable OS releases.

## Format

```text
MAJOR.MINOR.PATCH
```

Examples:

- `0.1.0`
- `0.2.0`
- `1.0.0`

## When To Increment

Patch:

- Typo fixes.
- Small documentation corrections.
- Validator rule corrections that do not change the OS surface.

Minor:

- New workflows.
- New governance assets.
- New adapter support.
- New example packs.
- New release tooling.

Major:

- Breaking workflow schema changes.
- Major context-library restructuring.
- Adapter contract changes that require reinstalling or remapping user environments.

## Release Metadata

Each release should update:

- `VERSION`
- `CHANGELOG.md`
- `OS_MANIFEST.md`
- `docs/maintenance/release-checklist.md` if the process changes
