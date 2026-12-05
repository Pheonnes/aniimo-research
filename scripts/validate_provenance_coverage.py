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
    assignment_rows = assignments.get("rows", [])
    require(len(assignment_rows) == 585, "Consolidated work-ability assignment count changed from 585.")
    require(all(row.get("assignment_id") and row.get("source_ref") for row in assignment_rows),
            "Consolidated work-ability rows are missing stable assignment IDs or row-level source references.")
    require(all(row["source_ref"].get("source_dataset_path")
                and row["source_ref"].get("source_record_id")
                and row["source_ref"].get("source_row_index") is not None
                and row["source_ref"].get("source_url")
                and row["source_ref"].get("source_captured_at")
                for row in assignment_rows),
            "Consolidated work-ability source references are missing required source-row metadata.")

    facilities = load("data/homeland/facilities/facility-specifications.json")["facilities"]
    require(len(facilities) == 29, "Facility specification count changed from 29.")
    require(all(row.get("source_paths") for row in facilities),
            "One or more facility records have no source paths.")
    require(all(
        isinstance(row.get("specification"), dict)
        and all(isinstance(field, dict) and field.get("status") for field in row["specification"].values())
        for row in facilities
    ), "One or more facility specification fields lack an explicit status.")

    resource_facility_ids = {"farmland", "mine", "well", "woodland"}
    audited_facility_ids = resource_facility_ids | {"carousel-mill", "crafting-table", "jukebox-dryer", "claw-game-cooker", "simmering-pot"}
    resource_facilities = [row for row in facilities if row.get("facility_id") in resource_facility_ids]
    audited_facilities = [row for row in facilities if row.get("facility_id") in audited_facility_ids]
    require(len(resource_facilities) == 4, "Expected four resource-production facility specifications.")
    require(len(audited_facilities) == 9, "Expected nine facility families in the field-level provenance audit.")
    field_lineage_rows = [
        (facility, field_name, field)
        for facility in audited_facilities
        for field_name, field in facility.get("specification", {}).items()
        if field.get("status") == "source_reported"
    ]
    require(all(field.get("source_refs") for _, _, field in field_lineage_rows),
            "A source-reported resource-facility specification field is missing field-level source references.")
    require(all(
        ref.get("source_path") in facility.get("source_paths", [])
        and ref.get("source_url")
        and ref.get("source_section")
        and ref.get("evidence_class")
        and ref.get("verification_status")
        for facility, _, field in field_lineage_rows
        for ref in field.get("source_refs", [])
    ), "A resource-facility field source reference is incomplete or points outside the facility's declared source paths.")
    require(all(len(facility["specification"]["placement_cap_schedule"].get("source_refs", [])) >= 2
                for facility in resource_facilities),
            "Resource-facility placement schedules must retain multiple source references where cross-checks are documented.")

    graph = load("data/homeland/resources/canonical-items-and-dependency-edges.json")
    for collection in ["formulas", "input_edges", "output_edges", "resource_formula_links", "downstream_consumer_edges"]:
        require(all(row.get("source_path") for row in graph.get(collection, [])),
                f"Production graph {collection} has records without source_path.")
    # Item-level lineage: each canonical item must link to its source-native row,
    # normalized formula output, or source-native byproduct field.
    source_catalogue = load("data/homeland/resources/resource-production-source-catalogue.json")
    source_rows = {}
    source_metadata = {}
    for source in source_catalogue.get("sources", []):
        facility_key = source["facility"].lower()
        if source.get("path", "").endswith(("recipes.md", "outputs.md")) or "lifecycle" in source.get("path", ""):
            source_metadata.setdefault(facility_key, source)
    for facility, group in source_catalogue.get("catalogue", {}).items():
        for row in group.get("records", []):
            source_id = row.get("formula_id") or row.get("output_id")
            source_rows[(facility, source_id)] = row
    formula_by_id = {row["formula_id"]: row for row in graph.get("formulas", [])}
    resource_links = {(row["facility_id"], row["source_record_id"], row["output_item_id"]): row
                      for row in graph.get("resource_formula_links", [])}
    item_rows = graph.get("items", [])
    require(len(item_rows) == 240, "Production graph item count changed from 240.")
    require(all(row.get("source_refs") for row in item_rows),
            "One or more canonical production items have no item-level source_refs.")
    for item in item_rows:
        for ref in item.get("source_refs", []):
            relation = ref.get("relationship")
            if relation == "formula_output":
                formula = formula_by_id.get(ref.get("source_record_id"))
                require(bool(formula and formula.get("output_item_id") == item["item_id"]
                             and formula.get("source_path") == ref.get("source_path")
                             and formula.get("source_section") == ref.get("source_section")),
                        f"Item lineage formula reference does not resolve for {item['item_id']}.")
            elif relation == "resource_output":
                key = (ref.get("source_facility_id"), ref.get("source_record_id"), item["item_id"])
                link = resource_links.get(key)
                row = source_rows.get((ref.get("source_facility_id"), ref.get("source_record_id")))
                meta = source_metadata.get(ref.get("source_facility_id"))
                require(bool(link and row and meta
                             and ref.get("source_dataset_path") == "data/homeland/resources/resource-production-source-catalogue.json"
                             and ref.get("source_path") == meta.get("path")
                             and ref.get("source_url") == meta.get("source_url")
                             and ref.get("source_snapshot") == meta.get("source_snapshot")
                             and ref.get("source_field") in ("output", "output_id")),
                        f"Item lineage resource-row reference does not resolve for {item['item_id']}.")
            elif relation == "byproduct":
                row = source_rows.get((ref.get("source_facility_id"), ref.get("source_record_id")))
                meta = source_metadata.get(ref.get("source_facility_id"))
                field = ref.get("source_field")
                expected_item = {"mineral_sand_byproduct": "item-mineral-sand",
                                 "wood_block_byproduct": "item-wood-block"}.get(field)
                require(bool(row and meta and expected_item == item["item_id"]
                             and row.get(field) not in (None, 0)
                             and ref.get("source_path") == meta.get("path")
                             and ref.get("source_url") == meta.get("source_url")
                             and ref.get("source_snapshot") == meta.get("source_snapshot")),
                        f"Item lineage byproduct reference does not resolve for {item['item_id']}.")
            else:
                require(False, f"Unknown item lineage relationship for {item['item_id']}: {relation!r}.")
    item_count = len(item_rows)
    item_ref_count = sum(len(row.get("source_refs", [])) for row in item_rows)
    require(graph.get("summary", {}).get("items_with_source_lineage") == item_count,
            "Production graph item lineage summary does not match item records.")
    require(graph.get("summary", {}).get("item_source_reference_links") == item_ref_count,
            "Production graph item source-reference count does not match item records.")

    rv = load("data/homeland/rv-progression/rv-upgrade-costs-1-22-2026-12-03.json")
    rv_levels = rv.get("levels", [])
    require(len(rv_levels) == 22, "RV cost ledger should cover RV1-RV22.")
    require(bool(rv.get("source")) and bool(rv.get("source_url")) and bool(rv.get("captured_at")) and bool(rv.get("evidence_class")),
            "RV cost ledger is missing file-level source metadata.")
    require(records_have(rv_levels, ["source_ref"]), "RV level rows are missing record-level source references.")
    require(all(row["source_ref"].get("source_url") == rv.get("source_url")
                and row["source_ref"].get("source_record_id") == f"rv-level-{row['rv']:02d}"
                and row["source_ref"].get("captured_at") == rv.get("captured_at")
                and row["source_ref"].get("evidence_class") == rv.get("evidence_class")
                for row in rv_levels), "RV level source references do not match the declared primary source metadata.")
    require(all(bool(row.get("dispute_ref")) for row in rv_levels if row["rv"] in (21, 22)),
            "RV21/RV22 ore disputes are missing links to their dispute evidence record.")
    require(any(row["rv"] == 15 and row.get("cross_source_refs") for row in rv_levels),
            "RV15 reward conflict is missing its second-source reference.")

    quests = load("data/progression/main-story-quest-rewards-23-2026-12-03.json")
    quest_rows = quests.get("quests", [])
    require(len(quest_rows) == 23 and bool(quests.get("source")) and bool(quests.get("retrieved_date")),
            "Quest reward catalogue is missing file-level source metadata or expected quest coverage.")
    require(records_have(quest_rows, ["source_ref"]), "Quest reward rows are missing record-level source references.")
    require(all(row["source_ref"].get("source_url") == quests["source"].get("url")
                and row["source_ref"].get("source_record_id") == row["quest_id"]
                and row["source_ref"].get("captured_at") == quests.get("retrieved_date")
                and row["source_ref"].get("stated_build") == quests["source"].get("stated_build")
                for row in quest_rows), "Quest reward source references do not resolve to the declared page and quest rows.")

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
    print(f"Record-level source lineage checked: {len(assignment_rows)} work-ability assignments, {len(rv_levels)} RV levels and {len(quest_rows)} Main Story quest rewards. File-level source metadata checked: 21 RV baseline rows.")
    print(f"Facility source paths/field statuses checked: {len(facilities)}. Production formula/edge paths checked; "
          f"{item_count} item identities and {item_ref_count} item-source links checked.")
    if failures:
        print("\nPROVENANCE FAILURES:")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("Required provenance fields and declared source paths passed for the audited core datasets.")
    print("This is a metadata-presence and declared-link audit, not a source-accuracy or full field-attribution audit.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
