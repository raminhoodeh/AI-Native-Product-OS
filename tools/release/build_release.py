#!/usr/bin/env python3
"""Build a distributable AI-Native Product Manager OS zip package."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path


PACKAGE_NAME = "ai-native-pm-os"

EXCLUDED_DIRS = {
    ".git",
    ".local",
    "dist",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "build",
    "credentials",
    "secrets",
}

EXCLUDED_SUFFIXES = {
    ".log",
    ".pyc",
    ".pyo",
    ".pem",
    ".key",
}

EXCLUDED_FILENAMES = {
    ".DS_Store",
}

EXCLUDED_PREFIXES = (
    ".env",
)

EXCLUDED_RELATIVE_PATHS = {
    ".claude/settings.local.json",
}


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build an AI-Native Product Manager OS release package.")
    parser.add_argument(
        "--root",
        default=os.getcwd(),
        help="Repository root. Defaults to the current working directory.",
    )
    parser.add_argument(
        "--skip-validation",
        action="store_true",
        help="Build without running the validator. Use only for local debugging.",
    )
    return parser.parse_args(argv)


def read_version(root: Path) -> str:
    version_path = root / "VERSION"
    version = version_path.read_text(encoding="utf-8").strip()
    if not version:
        raise RuntimeError("VERSION is empty")
    return version


def run_validation(root: Path) -> None:
    validator = root / "tools/validators/pm_os_validate.py"
    result = subprocess.run(
        [sys.executable, str(validator)],
        cwd=root,
        check=False,
        text=True,
        capture_output=True,
    )
    if result.stdout:
        print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)
    if result.returncode != 0:
        raise RuntimeError("validation failed; release package was not built")


def should_include(path: Path, root: Path) -> bool:
    relative = path.relative_to(root)
    relative_text = str(relative)
    if relative_text in EXCLUDED_RELATIVE_PATHS:
        return False
    parts = relative.parts
    if any(part in EXCLUDED_DIRS for part in parts):
        return False
    if path.name in EXCLUDED_FILENAMES:
        return False
    if any(path.name.startswith(prefix) for prefix in EXCLUDED_PREFIXES):
        return False
    if path.suffix in EXCLUDED_SUFFIXES:
        return False
    lowered_name = path.name.lower()
    if "credential" in lowered_name or "secret" in lowered_name or "service-account" in lowered_name:
        return False
    if parts and parts[0] == "outputs":
        return path.name == ".gitkeep" or str(relative) == "outputs/README.md"
    return True


def collect_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if should_include(path, root):
            files.append(path)
    return sorted(files, key=lambda item: str(item.relative_to(root)))


def build_zip(root: Path, version: str, files: list[Path]) -> tuple[Path, Path]:
    dist_dir = root / "dist"
    dist_dir.mkdir(exist_ok=True)
    package_stem = f"{PACKAGE_NAME}-v{version}"
    zip_path = dist_dir / f"{package_stem}.zip"
    manifest_path = dist_dir / f"{package_stem}-manifest.json"

    if zip_path.exists():
        zip_path.unlink()
    if manifest_path.exists():
        manifest_path.unlink()

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            relative = path.relative_to(root)
            archive.write(path, arcname=f"{package_stem}/{relative}")

    manifest = {
        "package": PACKAGE_NAME,
        "version": version,
        "built_at": datetime.now(timezone.utc).isoformat(),
        "zip_path": str(zip_path.relative_to(root)),
        "file_count": len(files),
        "excluded": {
            "directories": sorted(EXCLUDED_DIRS),
            "suffixes": sorted(EXCLUDED_SUFFIXES),
            "filenames": sorted(EXCLUDED_FILENAMES),
            "prefixes": list(EXCLUDED_PREFIXES),
            "outputs_policy": "include outputs/README.md and .gitkeep placeholders only",
        },
        "files": [str(path.relative_to(root)) for path in files],
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return zip_path, manifest_path


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    root = Path(args.root).resolve()
    version = read_version(root)
    if not args.skip_validation:
        run_validation(root)
    files = collect_files(root)
    zip_path, manifest_path = build_zip(root, version, files)
    print(f"Built {zip_path.relative_to(root)}")
    print(f"Wrote {manifest_path.relative_to(root)}")
    print(f"Included {len(files)} files")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except RuntimeError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
