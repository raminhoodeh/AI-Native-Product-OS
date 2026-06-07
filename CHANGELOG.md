# Changelog

All notable changes to the AI-Native Product Manager OS should be recorded here.

## 0.1.0 - Stage 10 Release Candidate

This is the first universal plug-and-play release candidate.

### Added

- Universal repository architecture.
- Base context library with 11 canonical files.
- Runtime-neutral workflow library.
- Runtime adapters for Codex, Claude Code, Cursor, and Antigravity.
- First-session and setup checklist flow.
- AI governance assets and governance review workflow.
- Install validator for portability, privacy, workflow metadata, adapter coverage, governance wiring, and examples.
- Fictional company and AI feature examples.
- Release packaging workflow and maintenance docs.
- Adapter workflow index generator and Claude Code skill wrapper generator.
- Adapter sync check in validation.

### Distribution Notes

- No real company data should be included.
- Local work remains in `.local/` or ignored `outputs/` content.
- Run `python3 tools/generators/generate_adapters.py --check` before release.
- Run `python3 tools/release/build_release.py` before sharing a release package.
