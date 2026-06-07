#!/usr/bin/env python3
"""Validate a distributable AI-Native Product Manager OS install.

The validator intentionally uses only the Python standard library so it can run
inside any AI coder without installing dependencies.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
from urllib.parse import unquote


ROOT_FILES = [
    "README.md",
    "INSTALL.md",
    "QUICKSTART.md",
    "FIRST_SESSION.md",
    "SETUP_CHECKLIST.md",
    "OS_MANIFEST.md",
    "CONTRIBUTING.md",
    "LICENSE.md",
    "VERSION",
    "CHANGELOG.md",
    "RELEASE.md",
    ".gitignore",
]

ROOT_DIRS = [
    "core",
    "adapters",
    "docs",
    "examples",
    "tools",
    "outputs",
]

BASE_CONTEXT_FILES = [
    "voice-guide.md",
    "business-info.md",
    "product-context.md",
    "user-context.md",
    "strategy-priorities.md",
    "stakeholders.md",
    "metrics.md",
    "meetings.md",
    "design-system.md",
    "decision-log.md",
    "career-impact-log.md",
]

WORKFLOW_FILES = [
    "core/workflows/context/voice-guide-drafter.md",
    "core/workflows/context/business-context-drafter.md",
    "core/workflows/research/user-research-synthesis.md",
    "core/workflows/research/interview-guide.md",
    "core/workflows/product/prd-draft.md",
    "core/workflows/product/prd-review-panel.md",
    "core/workflows/product/spec-to-prototype.md",
    "core/workflows/strategy/strategy-memo.md",
    "core/workflows/strategy/roadmap-update.md",
    "core/workflows/strategy/decision-log.md",
    "core/workflows/communication/stakeholder-update.md",
    "core/workflows/metrics/impact-sizing.md",
    "core/workflows/metrics/metrics-framework.md",
    "core/workflows/execution/meeting-notes.md",
    "core/workflows/execution/launch-checklist.md",
    "core/workflows/governance/governance-review.md",
]

GOVERNANCE_FILES = [
    "ai-behavior-contract.md",
    "eval-set-template.md",
    "llm-as-judge-template.md",
    "risk-register.md",
    "guardrail-checklist.md",
    "cost-latency-worksheet.md",
    "rollout-gates.md",
    "audit-trail.md",
    "kill-criteria.md",
    "human-review-rubric.md",
]

ADAPTER_FILES = [
    "adapters/adapter-map.md",
    "adapters/workflow-index.md",
    "adapters/codex/AGENTS.md",
    "adapters/codex/install.md",
    "adapters/claude-code/CLAUDE.md",
    "adapters/claude-code/install.md",
    "adapters/cursor/.cursorrules",
    "adapters/cursor/operating-instructions.md",
    "adapters/cursor/install.md",
    "adapters/antigravity/operating-instructions.md",
    "adapters/antigravity/install.md",
]

RELEASE_FILES = [
    "tools/release/build_release.py",
    "docs/maintenance/release-checklist.md",
    "docs/maintenance/privacy-review.md",
    "docs/maintenance/adapter-sync.md",
    "docs/maintenance/versioning.md",
]

GENERATOR_FILES = [
    "tools/generators/generate_adapters.py",
]

OUTPUT_PLACEHOLDERS = [
    "outputs/prds/.gitkeep",
    "outputs/analyses/.gitkeep",
    "outputs/research-synthesis/.gitkeep",
    "outputs/roadmaps/.gitkeep",
    "outputs/status-updates/.gitkeep",
    "outputs/prototypes/.gitkeep",
    "outputs/decisions/.gitkeep",
    "outputs/meeting-notes/.gitkeep",
]

EXAMPLE_FILES = [
    "examples/README.md",
    "examples/fictional-company/README.md",
    "examples/fictional-company/context-library/base/voice-guide.md",
    "examples/fictional-company/context-library/base/business-info.md",
    "examples/fictional-company/context-library/base/product-context.md",
    "examples/fictional-company/context-library/base/user-context.md",
    "examples/fictional-company/context-library/base/strategy-priorities.md",
    "examples/fictional-company/context-library/base/stakeholders.md",
    "examples/fictional-company/context-library/base/metrics.md",
    "examples/fictional-company/context-library/base/meetings.md",
    "examples/fictional-company/context-library/base/design-system.md",
    "examples/fictional-company/context-library/base/decision-log.md",
    "examples/fictional-company/context-library/base/career-impact-log.md",
    "examples/fictional-company/outputs/first-session-summary.md",
    "examples/fictional-ai-feature/README.md",
    "examples/fictional-ai-feature/feature-brief.md",
    "examples/fictional-ai-feature/governance/ai-behavior-contract.md",
    "examples/fictional-ai-feature/governance/eval-set.md",
    "examples/fictional-ai-feature/governance/guardrail-checklist.md",
    "examples/fictional-ai-feature/governance/risk-register.md",
    "examples/fictional-ai-feature/governance/cost-latency-worksheet.md",
    "examples/fictional-ai-feature/governance/rollout-gates.md",
    "examples/fictional-ai-feature/governance/kill-criteria.md",
    "examples/fictional-ai-feature/governance/audit-trail.md",
    "examples/fictional-ai-feature/governance/human-review-rubric.md",
    "examples/fictional-ai-feature/governance/llm-as-judge-rubric.md",
    "examples/fictional-ai-feature/outputs/prds/risk-brief-assistant-prd.md",
    "examples/fictional-ai-feature/outputs/prds/risk-brief-assistant-review-panel.md",
    "examples/fictional-ai-feature/outputs/analyses/risk-brief-assistant-governance-review.md",
]

IGNORED_DIRS = {
    ".git",
    ".local",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
}

LINK_CHECK_EXCLUDED_PREFIXES = (
    "docs/course/source-export/",
)

FRONTMATTER_REQUIRED = {
    "id",
    "title",
    "category",
    "primary_output",
    "requires_tools",
    "status",
}

WORKFLOW_REQUIRED_HEADINGS = [
    "## Purpose",
    "## Best For",
    "## Inputs",
    "## Context To Read",
    "## Steps",
    "## Output",
    "## Quality Checklist",
    "## Follow-Up Workflows",
]

ALLOWED_WORKFLOW_CATEGORIES = {
    "context",
    "product",
    "research",
    "strategy",
    "communication",
    "metrics",
    "execution",
    "governance",
}

SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")

SECRET_PATTERNS = [
    (re.compile(r"(?i)\b(api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?[A-Za-z0-9_\-.]{12,}"), "possible credential assignment"),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"), "possible OpenAI-style API key"),
    (re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b"), "possible Anthropic-style API key"),
    (re.compile(r"-----BEGIN (RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"), "private key block"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "possible AWS access key"),
]

PRIVATE_REFERENCE_PATTERNS = [
    (re.compile(r"/Users/[A-Za-z0-9_.-]+/"), "local macOS user path"),
    (re.compile("(?i)\\b" + "Big" + "Query" + r" credentials\b"), "credential folder reference"),
    (re.compile("(?i)\\b" + "gen-" + r"lang-client-[^\s`]+\.json\b"), "generated credential file reference"),
]

MARKDOWN_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


@dataclass
class Finding:
    level: str
    check: str
    path: str
    message: str


class Validator:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.findings: list[Finding] = []

    def error(self, check: str, path: str, message: str) -> None:
        self.findings.append(Finding("ERROR", check, path, message))

    def warn(self, check: str, path: str, message: str) -> None:
        self.findings.append(Finding("WARN", check, path, message))

    def exists(self, relative_path: str) -> bool:
        return (self.root / relative_path).exists()

    def read_text(self, path: Path) -> str:
        try:
            return path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            return path.read_text(encoding="utf-8", errors="replace")

    def markdown_files(self) -> Iterable[Path]:
        for path in self.root.rglob("*.md"):
            if self.is_ignored(path):
                continue
            yield path

    def text_files(self) -> Iterable[Path]:
        allowed_suffixes = {".md", ".txt", ".json", ".toml", ".yaml", ".yml", ".py", ".gitignore"}
        for path in self.root.rglob("*"):
            if self.is_ignored(path) or not path.is_file():
                continue
            if path.name == ".cursorrules" or path.suffix in allowed_suffixes:
                yield path

    def is_ignored(self, path: Path) -> bool:
        relative_parts = path.relative_to(self.root).parts
        return any(part in IGNORED_DIRS for part in relative_parts)

    def relative(self, path: Path) -> str:
        return str(path.relative_to(self.root))

    def run(self) -> int:
        self.check_required_layout()
        self.check_release_metadata()
        self.check_adapter_generation_sync()
        self.check_workflows()
        self.check_adapters()
        self.check_governance_references()
        self.check_examples()
        self.check_markdown_links()
        self.check_privacy_and_secrets()
        self.check_gitignore()
        return 1 if any(f.level == "ERROR" for f in self.findings) else 0

    def check_required_layout(self) -> None:
        for relative_path in ROOT_FILES:
            if not self.exists(relative_path):
                self.error("layout", relative_path, "required root file is missing")
        for relative_path in ROOT_DIRS:
            if not self.exists(relative_path):
                self.error("layout", relative_path, "required root directory is missing")
        for filename in BASE_CONTEXT_FILES:
            relative_path = f"core/context-library/base/{filename}"
            if not self.exists(relative_path):
                self.error("context", relative_path, "required base context file is missing")
        for relative_path in WORKFLOW_FILES:
            if not self.exists(relative_path):
                self.error("workflow", relative_path, "required workflow file is missing")
        for filename in GOVERNANCE_FILES:
            relative_path = f"core/governance/{filename}"
            if not self.exists(relative_path):
                self.error("governance", relative_path, "required governance file is missing")
        for relative_path in RELEASE_FILES:
            if not self.exists(relative_path):
                self.error("release", relative_path, "required release file is missing")
        for relative_path in GENERATOR_FILES:
            if not self.exists(relative_path):
                self.error("generators", relative_path, "required generator file is missing")
        for relative_path in OUTPUT_PLACEHOLDERS:
            if not self.exists(relative_path):
                self.warn("outputs", relative_path, "expected output placeholder is missing")
        for relative_path in EXAMPLE_FILES:
            if not self.exists(relative_path):
                self.error("examples", relative_path, "required fictional example file is missing")

    def check_release_metadata(self) -> None:
        version_path = self.root / "VERSION"
        if version_path.exists():
            version = self.read_text(version_path).strip()
            if not SEMVER_RE.match(version):
                self.error("release", "VERSION", "version must use MAJOR.MINOR.PATCH format")
            changelog_path = self.root / "CHANGELOG.md"
            if changelog_path.exists() and version not in self.read_text(changelog_path):
                self.error("release", "CHANGELOG.md", f"current VERSION `{version}` is missing from changelog")
        release_guide = self.root / "RELEASE.md"
        if release_guide.exists() and "tools/release/build_release.py" not in self.read_text(release_guide):
            self.error("release", "RELEASE.md", "release guide must reference the package builder")

    def check_adapter_generation_sync(self) -> None:
        generator = self.root / "tools/generators/generate_adapters.py"
        if not generator.exists():
            return
        result = subprocess.run(
            [sys.executable, str(generator), "--check", "--root", str(self.root)],
            cwd=self.root,
            check=False,
            text=True,
            capture_output=True,
        )
        if result.returncode != 0:
            details = " ".join((result.stdout + " " + result.stderr).split())
            self.error("generators", "tools/generators/generate_adapters.py", details or "adapter generation check failed")

    def check_workflows(self) -> None:
        for relative_path in WORKFLOW_FILES:
            path = self.root / relative_path
            if not path.exists():
                continue
            text = self.read_text(path)
            frontmatter = self.extract_frontmatter(text)
            if frontmatter is None:
                self.error("workflow", relative_path, "workflow is missing YAML-style frontmatter")
                continue
            missing_keys = FRONTMATTER_REQUIRED - set(frontmatter)
            for key in sorted(missing_keys):
                self.error("workflow", relative_path, f"workflow frontmatter missing `{key}`")
            category = frontmatter.get("category")
            if category and category not in ALLOWED_WORKFLOW_CATEGORIES:
                self.error("workflow", relative_path, f"invalid workflow category `{category}`")
            primary_output = frontmatter.get("primary_output")
            allowed_output_prefixes = ("outputs/", "core/context-library/base/")
            if primary_output and not primary_output.startswith(allowed_output_prefixes):
                self.error(
                    "workflow",
                    relative_path,
                    "`primary_output` must point inside `outputs/` or `core/context-library/base/`",
                )
            status = frontmatter.get("status")
            if status and status not in {"draft", "ready"}:
                self.error("workflow", relative_path, "`status` must be `draft` or `ready`")
            requires_tools = frontmatter.get("requires_tools")
            if requires_tools and requires_tools not in {"none", "optional", "required"}:
                self.error("workflow", relative_path, "`requires_tools` must be `none`, `optional`, or `required`")
            for heading in WORKFLOW_REQUIRED_HEADINGS:
                if heading not in text:
                    self.error("workflow", relative_path, f"workflow missing heading `{heading}`")

    def extract_frontmatter(self, text: str) -> dict[str, str] | None:
        if not text.startswith("---\n"):
            return None
        end = text.find("\n---\n", 4)
        if end == -1:
            return None
        frontmatter_text = text[4:end]
        values: dict[str, str] = {}
        for line in frontmatter_text.splitlines():
            if not line.strip() or line.strip().startswith("#"):
                continue
            if ":" not in line:
                continue
            key, value = line.split(":", 1)
            values[key.strip()] = value.strip()
        return values

    def check_adapters(self) -> None:
        for relative_path in ADAPTER_FILES:
            if not self.exists(relative_path):
                self.error("adapter", relative_path, "required adapter file is missing")
                continue
            text = self.read_text(self.root / relative_path)
            if "core/" not in text:
                self.warn("adapter", relative_path, "adapter does not visibly point back to `core/`")
        claude_skills_dir = self.root / "adapters/claude-code/.claude/skills"
        if not claude_skills_dir.exists():
            self.error("adapter", "adapters/claude-code/.claude/skills", "Claude Code skills directory is missing")
        else:
            skill_files = sorted(claude_skills_dir.glob("*/SKILL.md"))
            if len(skill_files) < len(WORKFLOW_FILES):
                self.warn(
                    "adapter",
                    "adapters/claude-code/.claude/skills",
                    f"expected at least {len(WORKFLOW_FILES)} skill wrappers, found {len(skill_files)}",
                )

    def check_governance_references(self) -> None:
        required_refs = [
            ("README.md", "governance"),
            ("OS_MANIFEST.md", "core/governance/"),
            ("SETUP_CHECKLIST.md", "core/governance/ai-behavior-contract.md"),
            ("FIRST_SESSION.md", "core/workflows/governance/governance-review.md"),
            ("QUICKSTART.md", "core/workflows/governance/governance-review.md"),
            ("INSTALL.md", "docs/setup/governance-install.md"),
            ("core/templates/base/prd-template.md", "Required Governance Assets"),
            ("core/workflows/product/prd-draft.md", "core/governance/ai-behavior-contract.md"),
            ("core/workflows/execution/launch-checklist.md", "core/governance/rollout-gates.md"),
        ]
        for relative_path, expected in required_refs:
            path = self.root / relative_path
            if not path.exists():
                continue
            if expected not in self.read_text(path):
                self.error("governance", relative_path, f"missing governance reference `{expected}`")

    def check_examples(self) -> None:
        examples_dir = self.root / "examples"
        if not examples_dir.exists():
            return
        for path in examples_dir.rglob("*.md"):
            if self.is_ignored(path):
                continue
            relative_path = self.relative(path)
            text = self.read_text(path)
            first_section = text[:800].lower()
            if "fictional" not in first_section:
                self.error("examples", relative_path, "example file must be clearly labeled fictional near the top")
            lower_text = text.lower()
            has_non_real_warning = "do not treat this as real" in lower_text or "do not treat any" in lower_text
            if not has_non_real_warning and relative_path != "examples/README.md":
                self.warn("examples", relative_path, "example should explicitly warn that its details are not real")

    def check_markdown_links(self) -> None:
        for path in self.markdown_files():
            if self.is_link_check_excluded(path):
                continue
            text = self.read_text(path)
            for match in MARKDOWN_LINK_RE.finditer(text):
                target = match.group(1).strip()
                if self.is_external_or_special_link(target):
                    continue
                clean_target = unquote(target.split("#", 1)[0].strip())
                if not clean_target:
                    continue
                candidate = (path.parent / clean_target).resolve()
                try:
                    candidate.relative_to(self.root)
                except ValueError:
                    self.error("links", self.relative(path), f"link points outside repository: `{target}`")
                    continue
                if not candidate.exists():
                    self.error("links", self.relative(path), f"broken internal link: `{target}`")

    def is_external_or_special_link(self, target: str) -> bool:
        lower = target.lower()
        return (
            lower.startswith("http://")
            or lower.startswith("https://")
            or lower.startswith("mailto:")
            or lower.startswith("file:")
            or lower.startswith("app://")
        )

    def is_link_check_excluded(self, path: Path) -> bool:
        relative_path = self.relative(path)
        return relative_path.startswith(LINK_CHECK_EXCLUDED_PREFIXES)

    def check_privacy_and_secrets(self) -> None:
        for path in self.text_files():
            text = self.read_text(path)
            relative_path = self.relative(path)
            for regex, label in SECRET_PATTERNS:
                for match in regex.finditer(text):
                    line_no = text.count("\n", 0, match.start()) + 1
                    self.error("privacy", relative_path, f"{label} at line {line_no}")
            for regex, label in PRIVATE_REFERENCE_PATTERNS:
                for match in regex.finditer(text):
                    line_no = text.count("\n", 0, match.start()) + 1
                    self.error("privacy", relative_path, f"{label} at line {line_no}")

    def check_gitignore(self) -> None:
        path = self.root / ".gitignore"
        if not path.exists():
            return
        text = self.read_text(path)
        required_patterns = [
            ".local/",
            ".env",
            ".env.*",
            "outputs/**",
            "node_modules/",
            "__pycache__/",
            "dist/",
            "build/",
            ".venv/",
            "venv/",
            "*.pem",
            "*.key",
            "*credentials*.json",
            "*service-account*.json",
            "credentials/",
            "secrets/",
        ]
        for pattern in required_patterns:
            if pattern not in text:
                self.error("gitignore", ".gitignore", f"missing required ignore pattern `{pattern}`")

    def print_report(self) -> None:
        if not self.findings:
            print("PM OS validation passed.")
            return
        for finding in self.findings:
            print(f"{finding.level}: [{finding.check}] {finding.path} - {finding.message}")
        error_count = sum(1 for finding in self.findings if finding.level == "ERROR")
        warning_count = sum(1 for finding in self.findings if finding.level == "WARN")
        print()
        print(f"Validation finished with {error_count} error(s) and {warning_count} warning(s).")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate an AI-Native Product Manager OS repository.")
    parser.add_argument(
        "--root",
        default=os.getcwd(),
        help="Repository root to validate. Defaults to the current working directory.",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    validator = Validator(Path(args.root))
    exit_code = validator.run()
    validator.print_report()
    return exit_code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
