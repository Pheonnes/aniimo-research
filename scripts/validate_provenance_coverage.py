#!/usr/bin/env python3
"""Audit declared provenance fields for high-priority canonical datasets.

This checks the presence of provenance metadata and source paths. It does not
verify source accuracy, source freshness, or every field's attribution.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
failures: list[str] = []
checks = 0


def load(path: str):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def require(condition: bool, message: str) -> None:
    global checks
    checks += 1
    if not condition:
        failures.append(message)


def records_have(rows, fields):
    return all(isinstance(row, dict) and all(row.get(field) not in (None, "") for field in fields) for row in rows)


def main() -> int:
    forms = load("data/aniimo/forms/multi-form-catalogue-225.json")["records"]
    require(len(forms) == 225, "Aniimo form catalogue should contain 225 records for this snapshot.")
    require(records_have(forms, ["source_url", "source_batch", "source_batch_row", "source_batch_blob_sha", "evidence_class", "verification_status", "raw_source_row"]),
            "Aniimo form records are missing required record-level provenance fields.")

    skills = load("data/aniimo/skills/skill-definitions-355.json")["records"]
    require(len(skills) == 355, "Skill catalogue should contain 355 records for this snapshot.")
    require(records_have(skills, ["source_page", "evidence_class", "verification_status"]),
            "Skill records are missing required record-level provenance fields.")

    traits = load("data/aniimo/traits/trait-definitions-72.json")["records"]
    require(len(traits) == 72, "Trait catalogue should contain 72 records for this snapshot.")
    require(records_have(traits, ["source_page", "evidence_class", "verification_status"]),
            "Trait records are missing required record-level provenance fields.")

    assignments = load("data/homeland/work-abilities/all-assignments-585-2026-12-03.json")
    require(len(assignments.get("rows", [])) == 585, "Consolidated work-ability assignment count changed from 585.")
    require(bool(assignments.get("source")) and bool(assignments.get("captured_at")),
            "Consolidated work-ability catalogue needs file-level source and capture timestamp.")

    facilities = load("data/homeland/facilities/facility-specifications.json")["facilities"]
    require(len(facilities) == 29, "Facility specification count changed from 29.")
    require(all(row.get("source_paths") for row in facilities),
            "One or more facility records have no source paths.")
    require(all(
        isinstance(row.get("specification"), dict)
        and all(isinstance(field, dict) and field.get("status") for field in row["specification"].values())
        for row in facilities
    ), "One or more facility specification fields lack an explicit status.")

    graph = load("data/homeland/resources/canonical-items-and-dependency-edges.json")
    for collection in ["formulas", "input_edges", "output_edges", "resource_formula_links", "downstream_consumer_edges"]:
        require(all(row.get("source_path") for row in graph.get(collection, [])),
                f"Production graph {collection} has records without source_path.")
    # Item identity rows currently rely on the graph's shared source scope and
    # aliases; per-item lineage remains a documented follow-up, not a pass claim.
    item_count = len(graph.get("items", []))

    rv = load("data/homeland/rv-progression/rv-upgrade-costs-1-22-2026-12-03.json")
    require(len(rv.get("levels", [])) == 22, "RV cost ledger should cover RV1-RV22.")
    require(bool(rv.get("source")) and bool(rv.get("source_url")) and bool(rv.get("captured_at")) and bool(rv.get("evidence_class")),
            "RV cost ledger is missing file-level source metadata.")

    quests = load("data/progression/main-story-quest-rewards-23-2026-12-03.json")
    require(len(quests.get("quests", [])) == 23 and bool(quests.get("source")) and bool(quests.get("retrieved_date")),
            "Quest reward catalogue is missing file-level source metadata or expected quest coverage.")

    weather = load("data/systems/weather/weather-linked-spawn-assignments-2026-12-03.json")
    require(records_have(weather.get("spawn_assignments", []), ["source", "source_snapshot", "verification_status"]),
            "Weather spawn assignments are missing record-level provenance.")
    require(records_have(weather.get("prismana_assignments", []), ["source", "source_snapshot", "verification_status"]),
            "Prismana assignments are missing record-level provenance.")

    baseline = load("data/homeland/worker-suitability/calculated-rv-staffing-baseline-2026-12-04.json")
    require(len(baseline.get("rv_capacity", [])) == 21 and baseline.get("sources") and baseline.get("method") and baseline.get("updated"),
            "RV staffing baseline needs declared inputs, method, update time and RV2-RV22 coverage.")

    print(f"Core provenance checks executed: {checks}.")
    print(f"Record-level provenance checked: {len(forms)} Aniimo forms, {len(skills)} skills, {len(traits)} traits, "
          f"{len(weather.get('spawn_assignments', []))} weather spawns and {len(weather.get('prismana_assignments', []))} Prismana assignments.")
    print(f"File-level source metadata checked: 585 work-ability assignments, 22 RV costs, 23 quest rewards and 21 RV baseline rows.")
    print(f"Facility source paths/field statuses checked: {len(facilities)}. Production formula/edge source paths checked; "
          f"{item_count} item identities still need item-level lineage review.")
    if failures:
        print("\nPROVENANCE FAILURES:")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("Required provenance fields and declared source paths passed for the audited core datasets.")
    print("This is a metadata-presence audit, not a source-accuracy or full field-attribution audit.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
