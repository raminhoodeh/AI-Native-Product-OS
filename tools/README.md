# Tools

Tooling for maintaining and packaging the OS.

Folders:

- `validators/` release checks for privacy, portability, links, workflow metadata, governance coverage, and adapter coverage.
- `generators/` generators that translate core workflow definitions into runtime adapter files.
- `release/` packaging tools for validated distributable releases.

No tool should require private credentials for the base OS.

## Validate The OS

Run:

```text
python3 tools/validators/pm_os_validate.py
```

Run this before distributing the OS or after changing `core/`, `adapters/`, `docs/`, or `examples/`.

## Regenerate Adapters

Run:

```text
python3 tools/generators/generate_adapters.py
```

Check sync:

```text
python3 tools/generators/generate_adapters.py --check
```

## Build A Release Package

Run:

```text
python3 tools/release/build_release.py
```

The package is written to `dist/`, which is ignored by git.
