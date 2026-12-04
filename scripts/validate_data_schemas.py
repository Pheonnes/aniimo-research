#!/usr/bin/env python3
"""Validate the dataset catalogue and every explicitly schema-mapped dataset."""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE_PATH = ROOT / "data/dataset-catalogue.json"
CATALOGUE_SCHEMA_PATH = ROOT / "schemas/dataset-catalogue.schema.json"
FORMAT_CHECKER = FormatChecker()


def load_json(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def errors_for(schema: dict, instance, label: str) -> list[str]:
    validator = Draft202012Validator(schema, format_checker=FORMAT_CHECKER)
    return [
        f"{label}: {error.message} at {list(error.absolute_path)}"
        for error in validator.iter_errors(instance)
    ]


def main() -> int:
    failures: list[str] = []
    catalogue = load_json(CATALOGUE_PATH)
    catalogue_schema = load_json(CATALOGUE_SCHEMA_PATH)

    Draft202012Validator.check_schema(catalogue_schema)
    failures.extend(errors_for(catalogue_schema, catalogue, "data/dataset-catalogue.json"))

    datasets = catalogue.get("datasets", [])
    if catalogue.get("summary", {}).get("total_files") != len(datasets):
        failures.append("Catalogue summary total_files does not match datasets length.")

    actual_data_files = {
        path.relative_to(ROOT).as_posix()
        for path in (ROOT / "data").rglob("*.json")
        if path.is_file() and "schemas" not in path.relative_to(ROOT).parts
    }
    registered_paths = {entry.get("path") for entry in datasets}
    for path in sorted(actual_data_files - registered_paths):
        failures.append(f"Unregistered data JSON file: {path}")
    for path in sorted(registered_paths - actual_data_files):
        failures.append(f"Catalogue path does not exist: {path}")

    runtime_counts = Counter(entry.get("floot_runtime_status") for entry in datasets)
    declared_consumers = sum(1 for entry in datasets if entry.get("downstream_consumers_status") == "declared_relationship_runtime_status_separate")
    summary = catalogue.get("summary", {})
    if summary.get("floot_runtime_status_counts") != dict(runtime_counts):
        failures.append("Catalogue Floot runtime-status summary does not match dataset entries.")
    if summary.get("downstream_consumer_declarations") != declared_consumers:
        failures.append("Catalogue downstream-consumer declaration count does not match dataset entries.")

    formal_claims = sum(1 for entry in datasets if entry.get("schema_path") and str(entry.get("schema_validation_status", "")).startswith("passed_"))
    if summary.get("formal_validation_claims") != formal_claims:
        failures.append("Catalogue formal_validation_claims does not match per-dataset validation statuses.")

    provenance_granularity_counts = Counter(entry.get("provenance_granularity") for entry in datasets)
    provenance_audit_status_counts = Counter(entry.get("provenance_audit_status") for entry in datasets)
    if summary.get("provenance_granularity_counts") != dict(provenance_granularity_counts):
        failures.append("Catalogue provenance-granularity summary does not match dataset entries.")
    if summary.get("provenance_audit_status_counts") != dict(provenance_audit_status_counts):
        failures.append("Catalogue provenance-audit summary does not match dataset entries.")

    mapped_count = 0
    validated_count = 0
    for entry in datasets:
        data_path = ROOT / entry["path"]
        schema_rel = entry.get("schema_path")
        mode = entry.get("schema_validation_mode", "not_mapped")

        if not schema_rel:
            if mode != "not_mapped":
                failures.append(f"{entry['path']}: schema mode must be not_mapped when schema_path is null.")
            continue

        mapped_count += 1
        schema_path = ROOT / schema_rel
        if not schema_path.is_file():
            failures.append(f"{entry['path']}: mapped schema does not exist: {schema_rel}")
            continue

        schema_doc = load_json(schema_path)
        Draft202012Validator.check_schema(schema_doc)
        data = load_json(data_path)

        if mode == "document":
            record_errors = errors_for(schema_doc, data, entry["path"])
        elif mode == "records":
            collection = entry.get("primary_collection")
            records = data.get(collection) if isinstance(data, dict) and collection else None
            if not isinstance(records, list):
                failures.append(
                    f"{entry['path']}: records mode requires array collection {collection!r}."
                )
                continue
            record_errors = []
            for index, record in enumerate(records):
                record_errors.extend(
                    errors_for(schema_doc, record, f"{entry['path']}[{collection}][{index}]")
                )
        else:
            failures.append(f"{entry['path']}: unknown schema_validation_mode {mode!r}.")
            continue

        if record_errors:
            failures.extend(record_errors)
        else:
            validated_count += 1
            print(f"PASS: {entry['path']} ({mode}; {schema_rel})")

    if mapped_count != catalogue.get("summary", {}).get("formal_schema_mappings"):
        failures.append(
            "Catalogue formal_schema_mappings does not match the number of schema-mapped datasets."
        )

    print(
        f"\nSchema-mapped datasets: {mapped_count}; "
        f"datasets passing validation: {validated_count}; "
        f"registered datasets: {len(datasets)}."
    )
    if failures:
        print("\nVALIDATION FAILURES:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("All catalogue and mapped-dataset schema checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
