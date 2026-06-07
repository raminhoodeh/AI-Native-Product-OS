# Maintenance

Maintenance docs define how to keep the OS clean over time.

## Topics

- `release-checklist.md`
- `privacy-review.md`
- `adapter-sync.md`
- `versioning.md`

## Standard Maintenance Loop

1. Update the OS surface.
2. Regenerate adapters with `python3 tools/generators/generate_adapters.py` if workflows changed.
3. Run `python3 tools/validators/pm_os_validate.py`.
4. Review privacy with `docs/maintenance/privacy-review.md`.
5. Build a release package with `python3 tools/release/build_release.py` when distributing.
6. Update `CHANGELOG.md`.
