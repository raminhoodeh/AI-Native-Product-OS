# Privacy Review

Use this review before distribution.

## Files That Must Stay Local

- `.local/`
- `.env`
- `.env.*`
- Generated user work in `outputs/` except `.gitkeep` placeholders and `outputs/README.md`
- Credentials, secrets, service-account files, private keys, cookies, and auth files
- Dependency folders and build artifacts

## Review Questions

- [ ] Does every example clearly say it is fictional?
- [ ] Are any real company, customer, stakeholder, metric, or roadmap details present?
- [ ] Are any local machine paths present?
- [ ] Are any credentials or credential filenames present?
- [ ] Are any generated outputs included outside fictional examples?
- [ ] Are any tool logs or temporary files included?

## Automated Check

Run:

```text
python3 tools/validators/pm_os_validate.py
```

Then build the package:

```text
python3 tools/release/build_release.py
```

The package builder excludes local and generated files by default, but human review is still required.
