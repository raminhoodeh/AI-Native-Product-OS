# Contributing

Contributions should keep the OS universal, portable, and safe to install.

## Rules

- Use fictional examples only.
- Keep real company, customer, or internal data out of the repository.
- Do not commit credentials, API keys, cookies, local auth files, or generated dependency folders.
- Put runtime-specific instructions in `adapters/`, not `core/`.
- Put generated user work in `outputs/`.
- Put local/private experiments in `.local/`.
- Prefer reusable workflows and templates over one-off prompts.

## Before Opening A Pull Request

Check:

- No private data is present.
- No local absolute paths are present.
- Internal links still work.
- Any dated model guidance is explicitly marked as dated.
- New workflow files define inputs, required context, output path, and quality checklist.
- `python3 tools/generators/generate_adapters.py --check` passes.
- `python3 tools/validators/pm_os_validate.py` passes.
- `python3 tools/release/build_release.py` passes when preparing a distributable release.
