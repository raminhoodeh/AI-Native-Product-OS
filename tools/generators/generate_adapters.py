#!/usr/bin/env python3
"""Generate thin runtime adapter files from core workflow definitions."""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path


CATEGORY_ORDER = [
    "context",
    "research",
    "product",
    "strategy",
    "communication",
    "metrics",
    "execution",
    "governance",
]

WORKFLOW_REQUIRED_KEYS = {
    "id",
    "title",
    "category",
    "primary_output",
    "requires_tools",
    "status",
}


@dataclass(frozen=True)
class Workflow:
    workflow_id: str
    title: str
    category: str
    primary_output: str
    status: str
    purpose: str
    path: Path


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate adapter files from core workflow definitions.")
    parser.add_argument(
        "--root",
        default=Path.cwd(),
        type=Path,
        help="Repository root. Defaults to the current working directory.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check adapter files without writing changes.",
    )
    return parser.parse_args(argv)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_frontmatter(text: str, path: Path) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError(f"{path} is missing frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError(f"{path} has unterminated frontmatter")
    frontmatter_text = text[4:end]
    values: dict[str, str] = {}
    for line in frontmatter_text.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip()
    missing = WORKFLOW_REQUIRED_KEYS - values.keys()
    if missing:
        missing_list = ", ".join(sorted(missing))
        raise ValueError(f"{path} missing frontmatter keys: {missing_list}")
    return values


def extract_section(text: str, heading: str) -> str:
    marker = f"## {heading}"
    start = text.find(marker)
    if start == -1:
        return ""
    section_start = text.find("\n", start)
    if section_start == -1:
        return ""
    next_heading = text.find("\n## ", section_start + 1)
    if next_heading == -1:
        next_heading = len(text)
    return text[section_start:next_heading].strip()


def first_sentence(text: str) -> str:
    one_line = " ".join(line.strip() for line in text.splitlines() if line.strip())
    if not one_line:
        return "Run the workflow from the AI-Native Product Manager OS."
    for separator in [". ", "? ", "! "]:
        index = one_line.find(separator)
        if index != -1:
            return one_line[: index + 1]
    return one_line


def discover_workflows(root: Path) -> list[Workflow]:
    workflows_dir = root / "core/workflows"
    workflows: list[Workflow] = []
    for path in workflows_dir.rglob("*.md"):
        if path.name in {"README.md", "workflow-schema.md", "workflow-routing.md"}:
            continue
        text = read_text(path)
        frontmatter = parse_frontmatter(text, path)
        purpose = first_sentence(extract_section(text, "Purpose"))
        workflows.append(
            Workflow(
                workflow_id=frontmatter["id"],
                title=frontmatter["title"],
                category=frontmatter["category"],
                primary_output=frontmatter["primary_output"],
                status=frontmatter["status"],
                purpose=purpose,
                path=path.relative_to(root),
            )
        )
    category_rank = {category: index for index, category in enumerate(CATEGORY_ORDER)}
    return sorted(workflows, key=lambda item: (category_rank.get(item.category, 99), item.workflow_id))


def render_adapter_index(workflows: list[Workflow]) -> str:
    lines = [
        "# Adapter Workflow Index",
        "",
        "Maintained from `core/workflows/` as part of Ramin Hoodeh's AI-Native Product Manager OS.",
        "",
        "Regenerate with:",
        "",
        "```text",
        "python3 tools/generators/generate_adapters.py",
        "```",
        "",
        "| ID | Title | Category | Primary Output | Workflow |",
        "| --- | --- | --- | --- | --- |",
    ]
    for workflow in workflows:
        lines.append(
            f"| `{workflow.workflow_id}` | {workflow.title} | {workflow.category} | "
            f"`{workflow.primary_output}` | `{workflow.path}` |"
        )
    lines.append("")
    return "\n".join(lines)


def render_claude_skills_readme(workflows: list[Workflow]) -> str:
    lines = [
        "# Claude Code Skills",
        "",
        "Maintained from `core/workflows/` as part of Ramin Hoodeh's AI-Native Product Manager OS.",
        "",
        "Regenerate with:",
        "",
        "```text",
        "python3 tools/generators/generate_adapters.py",
        "```",
        "",
        "Each skill is a thin wrapper that points Claude Code back to the universal workflow source of truth.",
        "",
        "| Skill | Workflow |",
        "| --- | --- |",
    ]
    for workflow in workflows:
        lines.append(f"| `{workflow.workflow_id}` | `{workflow.path}` |")
    lines.append("")
    return "\n".join(lines)


def render_claude_skill(workflow: Workflow) -> str:
    description = workflow.purpose.replace("`", "'")
    lines = [
        "---",
        f"name: {workflow.workflow_id}",
        f"description: {description}",
        "user-invocable: true",
        "---",
        "",
        f"Use the universal workflow at `{workflow.path}`.",
        "",
        "Read the workflow file first, then follow its Inputs, Context To Read, Steps, Output, and Quality Checklist exactly.",
        "",
    ]
    return "\n".join(lines)


def expected_files(root: Path, workflows: list[Workflow]) -> dict[Path, str]:
    files: dict[Path, str] = {
        root / "adapters/workflow-index.md": render_adapter_index(workflows),
        root / "adapters/claude-code/.claude/skills/README.md": render_claude_skills_readme(workflows),
    }
    for workflow in workflows:
        files[root / f"adapters/claude-code/.claude/skills/{workflow.workflow_id}/SKILL.md"] = render_claude_skill(workflow)
    return files


def write_files(files: dict[Path, str]) -> None:
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


def check_files(files: dict[Path, str], root: Path) -> int:
    failures: list[str] = []
    for path, expected in files.items():
        if not path.exists():
            failures.append(f"missing adapter file: {path.relative_to(root)}")
            continue
        actual = read_text(path)
        if actual != expected:
            failures.append(f"out of sync: {path.relative_to(root)}")
    if failures:
        for failure in failures:
            print(failure)
        print("Run `python3 tools/generators/generate_adapters.py` to regenerate adapters.")
        return 1
    print("Adapter generation check passed.")
    return 0


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    root = args.root.resolve()
    workflows = discover_workflows(root)
    files = expected_files(root, workflows)
    if args.check:
        return check_files(files, root)
    write_files(files)
    print(f"Updated {len(files)} adapter files from {len(workflows)} workflows.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
