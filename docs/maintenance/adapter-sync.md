# Adapter Sync

Runtime adapters should stay thin. `core/` is the source of truth.

## When To Review

Review adapter sync when:

- A workflow is added, renamed, or removed.
- A governance requirement changes.
- The onboarding path changes.
- Runtime-specific instructions are updated.

## Checks

- [ ] Run `python3 tools/generators/generate_adapters.py --check`.
- [ ] Codex instructions point back to `core/`.
- [ ] Claude Code instructions point back to `core/`.
- [ ] Claude Code skill wrappers point to the matching workflow files.
- [ ] Cursor instructions point back to `core/`.
- [ ] Antigravity instructions point back to `core/`.
- [ ] No adapter contains a divergent copy of a core workflow.

## Rule

Adapters translate runtime behavior. They should not become a second source of product-management truth.

If the sync check fails, run:

```text
python3 tools/generators/generate_adapters.py
```
