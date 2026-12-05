#!/usr/bin/env python3
"""Check repository-local references before and after structural migrations.

Checks Markdown links and selected path-bearing JSON fields. External URLs,
glob patterns, and non-repository identifiers are intentionally ignored.
This is a structural check; it does not validate game facts or source accuracy.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".venv", "__pycache__", "node_modules"}
MARKDOWN_LINK = re.compile(r"!?(?:\[[^\]]*\])\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")
HTML_LINK = re.compile(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
JSON_PATH_KEYS = {
    "$ref", "path", "source_path", "schema_path", "dataset_path",
    "source_dataset_path", "file", "file_path", "target_path",
    "evidence_path", "document_path",
}
REPO_PREFIXES = ("data/", "docs/", "schemas/", "scripts/", ".github/", "tests/")


def files_with_suffix(suffix: str):
    for path in ROOT.rglob(f"*{suffix}"):
        if path.is_file() and not any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            yield path


def is_external_or_nonpath(value: str) -> bool:
    value = value.strip()
    if not value or value.startswith(("#", "?", "data:", "javascript:")):
        return True
    parsed = urlsplit(value)
    return bool(parsed.scheme or parsed.netloc) or any(ch in value for ch in "*{}")


def resolve_local(raw: str, base: Path) -> Path | None:
    raw = unquote(raw.strip())
    if is_external_or_nonpath(raw):
        return None
    parsed = urlsplit(raw)
    target = parsed.path
    if not target:
        return None
    candidate = (ROOT / target.lstrip("/")) if target.startswith("/") else (base / target)
    try:
        return candidate.resolve()
    except OSError:
        return candidate


def exists_as_repo_target(target: Path) -> bool:
    try:
        target.relative_to(ROOT.resolve())
    except ValueError:
        return False
    if target.is_file():
        return True
    if target.is_dir():
        return True
    return False


def markdown_checks():
    failures = []
    checked = 0
    for file in files_with_suffix(".md"):
        text = file.read_text(encoding="utf-8")
        base = file.parent
        references = []
        references.extend(match.group(1) or match.group(2) for match in MARKDOWN_LINK.finditer(text))
        references.extend(match.group(1) for match in HTML_LINK.finditer(text))
        for raw in references:
            checked += 1
            # Repository-root-prefixed links are common in project indexes;
            # resolve them from ROOT regardless of the Markdown file location.
            root_relative = raw.lstrip("/")
            if root_relative.startswith(REPO_PREFIXES):
                target = resolve_local(root_relative, ROOT)
            else:
                target = resolve_local(raw, base)
            if target is not None and not exists_as_repo_target(target):
                failures.append(f"{file.relative_to(ROOT)}: broken local link: {raw}")
    return checked, failures


def json_path_checks():
    failures = []
    checked = 0

    def walk(value, file: Path, trail: str = "$"):
        nonlocal checked
        if isinstance(value, dict):
            for key, child in value.items():
                here = f"{trail}.{key}"
                if key in JSON_PATH_KEYS and isinstance(child, str):
                    raw = child.strip()
                    # Only treat explicit repository paths as file references.
                    if raw.startswith(REPO_PREFIXES):
                        checked += 1
                        target = resolve_local(raw, ROOT)
                        if target is not None and not exists_as_repo_target(target):
                            failures.append(f"{file.relative_to(ROOT)} {here}: missing repository path: {raw}")
                walk(child, file, here)
        elif isinstance(value, list):
            for index, child in enumerate(value):
                walk(child, file, f"{trail}[{index}]")

    for file in files_with_suffix(".json"):
        try:
            document = json.loads(file.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            # JSON syntax is covered by the existing workflow check.
            continue
        walk(document, file)
    return checked, failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="fail when unresolved references are found")
    args = parser.parse_args()
    md_count, md_failures = markdown_checks()
    json_count, json_failures = json_path_checks()
    failures = md_failures + json_failures
    print(f"Checked {md_count} Markdown links and {json_count} JSON path references.")
    if failures:
        print(f"\nREFERENCE FAILURES ({len(failures)}):")
        for failure in failures:
            print(f"- {failure}")
        if args.strict:
            return 1
        print("\\nAdvisory mode: unresolved legacy references are reported but do not fail CI.")
        return 0
    print("All checked repository-local references resolve.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
