# Release Checklist

Use this checklist before sharing the OS with another user.

## Preflight

- [ ] `VERSION` is updated.
- [ ] `CHANGELOG.md` includes the release.
- [ ] `OS_MANIFEST.md` reflects the current stage and required surfaces.
- [ ] `README.md`, `INSTALL.md`, and `QUICKSTART.md` point to the current onboarding path.

## Validation

- [ ] Run `python3 tools/generators/generate_adapters.py --check`.
- [ ] Run `python3 tools/validators/pm_os_validate.py`.
- [ ] Fix every `ERROR`.
- [ ] Review every `WARN`.

## Privacy

- [ ] Run the privacy review in `docs/maintenance/privacy-review.md`.
- [ ] Confirm `.local/` contains only local-only material.
- [ ] Confirm generated user work is not in the distributable package.
- [ ] Confirm examples are fictional.

## Package

- [ ] Run `python3 tools/release/build_release.py`.
- [ ] Confirm a zip exists in `dist/`.
- [ ] Confirm the release manifest exists in `dist/`.
- [ ] Confirm package contents do not include private, generated, dependency, or build-output files.

## Final Rule

Do not ship if validation fails or the package contains private material.
