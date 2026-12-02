#!/usr/bin/env python3
"""Dependency-free validation helpers for Aniimo research datasets."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_STATUSES = {
    "NOT STARTED", "IN PROGRESS", "PARTIALLY VERIFIED",
    "VERIFIED", "CONFLICTING EVIDENCE", "BLOCKED",
}
SECTION_ALIASES = {
    "combat": "combat",
    "combat skills": "combat",
    "offensive skills": "combat",
    "legacy combat": "legacy_combat",
    "legacy combat skills": "legacy_combat",
    "innate": "innate",
    "innate skills": "innate",
    "ultimate": "ultimate",
    "ultimate skills": "ultimate",
    "legacy innate": "legacy_innate",
    "legacy innate skills": "legacy_innate",
    "traits": "trait",
    "trait": "trait",
    "mobility": "mobility",
    "mobility skills": "mobility",
}


def normalize_section(section: str) -> str:
    """Map source headings to a stable skill-family label.

    Deliberately classify by source section, not by assumptions about whether
    an ability deals damage. This prevents new section headings being dumped
    into a generic non-offensive bucket.
    """
    key = re.sub(r"\s+", " ", section.strip().lower().replace("_", " "))
    if key not in SECTION_ALIASES:
        raise ValueError(f"Unrecognized skill section: {section!r}")
    return SECTION_ALIASES[key]


def validate_status_values(payload: object, label: str = "payload") -> list[str]:
    errors: list[str] = []
    if isinstance(payload, dict):
        for key, value in payload.items():
            if key == "status" and isinstance(value, str) and value not in ALLOWED_STATUSES:
                errors.append(f"{label}: invalid status {value!r}")
            errors.extend(validate_status_values(value, label))
    elif isinstance(payload, list):
        for value in payload:
            errors.extend(validate_status_values(value, label))
    return errors


def validate_json_files(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for path in sorted(root.rglob("*.json")):
        if ".git" in path.parts:
            continue
        try:
            with path.open(encoding="utf-8") as stream:
                payload = json.load(stream)
            errors.extend(validate_status_values(payload, str(path)))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path}: {exc}")
    return errors


def main() -> int:
    errors = validate_json_files()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("JSON syntax and top-level status checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
