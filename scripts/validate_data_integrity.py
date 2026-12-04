#!/usr/bin/env python3
"""Check stable keys, declared record counts, and core cross-dataset references."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
failures: list[str] = []
checks = 0


def load(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def require(condition: bool, message: str) -> None:
    global checks
    checks += 1
    if not condition:
        failures.append(message)


def unique(records, fields: list[str], label: str) -> None:
    values = []
    for row in records:
        if not isinstance(row, dict) or not all(field in row for field in fields):
            return
        values.append(tuple(str(row[field]) for field in fields))
    require(len(values) == len(set(values)), f"{label}: duplicate key {fields}.")


def main() -> int:
    catalogue = load("data/dataset-catalogue.json")
    # Declared record counts are checked only where the catalogue names one
    # unambiguous top-level array collection.
    for entry in catalogue["datasets"]:
        collection = entry.get("primary_collection")
        expected = entry.get("record_count")
        if not collection or expected is None or "+" in collection or "." in collection:
            continue
        document = load(entry["path"])
        records = document.get(collection) if isinstance(document, dict) else None
        if isinstance(records, list):
            require(
                len(records) == expected,
                f"{entry['path']}: {collection} has {len(records)} rows; catalogue says {expected}.",
            )

        # A primary key is checked only when every named key component is an
        # actual field on every row; descriptive pseudo-fields are not guessed.
        if isinstance(records, list):
            fields = [part.strip() for part in (entry.get("primary_key") or "").split("+")]
            if fields and all(fields) and all(
                isinstance(row, dict) and all(field in row for field in fields)
                for row in records
            ):
                unique(records, fields, entry["path"])

    forms = load("data/aniimo/forms/multi-form-catalogue-225.json")["records"]
    skills = load("data/aniimo/skills/skill-definitions-355.json")["records"]
    traits = load("data/aniimo/traits/trait-definitions-72.json")["records"]
    unique(forms, ["form_id"], "Aniimo forms")
    unique(skills, ["skill_id"], "Aniimo skills")
    unique(traits, ["trait_id"], "Aniimo traits")

    nav = load("data/homeland/facilities/facility-navigation-registry.json")
    specs = load("data/homeland/facilities/facility-specifications.json")
    nav_ids = {row["facility_id"] for row in nav["facilities"]}
    spec_ids = {row["facility_id"] for row in specs["facilities"]}
    unique(nav["facilities"], ["facility_id"], "Facility navigation registry")
    unique(specs["facilities"], ["facility_id"], "Facility specifications")
    require(nav_ids == spec_ids, "Facility navigation and specification facility IDs differ.")

    graph = load("data/homeland/resources/canonical-items-and-dependency-edges.json")
    item_ids = {row["item_id"] for row in graph["items"]}
    formula_ids = {row["formula_id"] for row in graph["formulas"]}
    unique(graph["items"], ["item_id"], "Production graph items")
    unique(graph["formulas"], ["formula_id"], "Production graph formulas")
    require(
        all(row["from_item_id"] in item_ids and row["to_formula_id"] in formula_ids
            for row in graph["input_edges"]),
        "Production graph contains an input edge with an unknown item or formula ID.",
    )
    require(
        all(row["from_formula_id"] in formula_ids and row["to_item_id"] in item_ids
            for row in graph["output_edges"]),
        "Production graph contains an output edge with an unknown formula or item ID.",
    )
    require(
        all(row["facility_id"] in nav_ids and row["output_item_id"] in item_ids
            for row in graph["resource_formula_links"]),
        "Resource formula link contains an unknown facility or output item ID.",
    )
    require(
        all(row["facility_id"] in nav_ids and row["item_id"] in item_ids
            for row in graph["byproduct_rules"]),
        "Byproduct rule contains an unknown facility or item ID.",
    )
    require(
        all(row["from_item_id"] in item_ids and row["downstream_facility_id"] in nav_ids
            for row in graph["downstream_consumer_edges"]),
        "Downstream-consumer edge contains an unknown item or facility ID.",
    )
    require(
        all(row["facility_id"] in nav_ids and row["output_item_id"] in item_ids
            for row in graph["formulas"]),
        "Production formula contains an unknown facility or output item ID.",
    )
    # Supporting Homeland operating datasets join to the canonical facility,
    # item and formula identities; they do not own duplicate identities.
    opiest = load("data/homeland/external-sources/opiest-named-item-facility-crosswalk-2026-12-04.json")
    opiest_items = opiest.get("named_item_examples", [])
    opiest_facilities = opiest.get("facility_crosswalk", [])
    require(len(opiest_items) == opiest.get("counts", {}).get("named_item_examples"),
            "OPIEST named-item example count does not match summary.")
    require(sum(1 for row in opiest_items if row.get("match_status") == "exact_canonical_name_match")
            == opiest.get("counts", {}).get("exact_item_matches"),
            "OPIEST exact item-match count does not match summary.")
    require(all(row.get("item_id") in item_ids for row in opiest_items
                if row.get("match_status") == "exact_canonical_name_match"),
            "OPIEST exact item match contains an unknown canonical item ID.")
    require(all(row.get("item_id") is None for row in opiest_items
                if row.get("match_status") != "exact_canonical_name_match"),
            "Unmatched OPIEST item names must retain null item_id.")
    require(all(row.get("canonical_id") in nav_ids for row in opiest_facilities),
            "OPIEST facility crosswalk contains an unknown canonical facility ID.")
    require(len(opiest_facilities) == opiest.get("counts", {}).get("canonical_facility_matches"),
            "OPIEST canonical facility-match count does not match summary.")

    constraints = load("data/homeland/facilities/facility-operating-constraints.json")
    supported = set(constraints["electric_mode"].get("supported_facility_ids", []))
    unsupported = set(constraints["electric_mode"].get("unsupported_facility_ids", []))
    require(supported | unsupported == nav_ids and not (supported & unsupported),
            "Facility operating constraints Electric-mode facility sets do not match the facility registry.")
    formula_ref_ids = formula_ids | {row["formula_id"] for row in graph["resource_formula_links"]}
    constraint_formula_ids = {
        formula_id
        for row in constraints.get("formula_environment_gates", [])
        for formula_id in row.get("formula_ids", [])
    }
    require(constraint_formula_ids <= formula_ref_ids,
            "Facility operating constraints contain formula IDs that do not resolve to canonical formulas/resource links.")

    resource_models = load("data/homeland/facilities/resource-production-operating-models.json")
    model_facilities = resource_models.get("facilities", [])
    require(len(model_facilities) == 4 and all(row.get("facility_id") in nav_ids for row in model_facilities),
            "Resource production operating models must cover four registered facilities.")
    source_catalogue = load("data/homeland/resources/resource-production-source-catalogue.json")
    source_formula_ids = {
        row.get("formula_id") or row.get("output_id")
        for group in source_catalogue.get("catalogue", {}).values()
        for row in group.get("records", [])
    }
    valid_formula_refs = formula_ref_ids | source_formula_ids

    def collect_formula_refs(value, key=None):
        found = set()
        if isinstance(value, dict):
            for child_key, child in value.items():
                if child_key == "formula_id" and isinstance(child, str):
                    found.add(child)
                elif child_key in ("formula_ids", "source_record_ids") and isinstance(child, list):
                    found.update(item for item in child if isinstance(item, str))
                found.update(collect_formula_refs(child, child_key))
        elif isinstance(value, list):
            for child in value:
                found.update(collect_formula_refs(child, key))
        return found

    model_formula_refs = collect_formula_refs(resource_models)
    require(model_formula_refs <= valid_formula_refs,
            "Resource operating models contain formula/source-record IDs that do not resolve to source or normalized formula records.")


    # The consolidated 585-row assignment catalogue must join one-to-one to
    # the exact source row in one of the 13 category captures.
    ability_sources = {}
    source_row_total = 0
    for entry in catalogue["datasets"]:
        if entry.get("record_role") not in ("ability_source_capture", "ability_cross_source_capture"):
            continue
        source_doc = load(entry["path"])
        ability = source_doc.get("ability") or source_doc.get("scope", {}).get("ability")
        source_meta = source_doc.get("source") or (source_doc.get("sources") or [{}])[0]
        for row_index, source_row in enumerate(source_doc.get("rows", [])):
            key = (source_row["species"], source_row["form"], ability, source_row["level"])
            require(key not in ability_sources,
                    f"Duplicate source work-ability row identity: {key}.")
            ability_sources[key] = {
                "path": entry["path"],
                "record_id": source_doc["record_id"],
                "row_index": row_index,
                "source_url": source_meta.get("url"),
                "source_site": source_meta.get("site"),
                "captured_at": source_meta.get("captured_at"),
            }
            source_row_total += 1
    assignments = load("data/homeland/work-abilities/all-assignments-585-2026-12-03.json")
    assignment_rows = assignments.get("rows", [])
    unique(assignment_rows, ["assignment_id"], "Consolidated work-ability assignments")
    require(len(assignment_rows) == 585 and source_row_total == 585,
            "Consolidated assignments and 13 source captures must both contain 585 rows.")
    require(len(assignment_rows) == len(ability_sources),
            "Consolidated assignment count does not equal unique source-row identity count.")
    for assignment in assignment_rows:
        key = (assignment["species"], assignment["form"], assignment["ability"], assignment["level"])
        source = ability_sources.get(key)
        ref = assignment.get("source_ref", {})
        require(bool(source and ref
                     and ref.get("source_dataset_path") == source["path"]
                     and ref.get("source_record_id") == source["record_id"]
                     and ref.get("source_collection") == "rows"
                     and ref.get("source_row_index") == source["row_index"]
                     and ref.get("source_url") == source["source_url"]
                     and ref.get("source_site") == source["source_site"]
                     and ref.get("source_captured_at") == source["captured_at"]
                     and ref.get("source_identity_scope") == "exact_species_form_ability_level_row_match"),
                f"Assignment source-row reference does not resolve exactly: {assignment.get('assignment_id')}.")
    require(assignments.get("assignment_count") == len(assignment_rows),
            "Consolidated work-ability assignment_count does not match rows.");
        # The source-native resource formula IDs are deliberately distinct from
    # normalized production-graph formula IDs; only item/facility links are joined.
    crosswalk = load("data/homeland/work-abilities/aniimo-form-identity-crosswalk.json")
    crosswalk_rows = crosswalk["records"]
    assignment_by_id = {row["assignment_id"]: row for row in assignment_rows}
    linked_assignment_ids = []
    for profile in crosswalk_rows:
        profile_ids = profile.get("assignment_ids", [])
        require(len(profile_ids) == profile["assignment_rows"],
                f"Crosswalk assignment ID count does not match profile count for {profile['species']}/{profile['form_as_reported']}.")
        for assignment_id in profile_ids:
            assignment = assignment_by_id.get(assignment_id)
            require(bool(assignment and assignment["species"] == profile["species"]
                         and assignment["form"] == profile["form_as_reported"]),
                    f"Crosswalk assignment ID does not resolve to its exact species-form profile: {assignment_id}.")
        linked_assignment_ids.extend(profile_ids)
    require(len(linked_assignment_ids) == len(assignment_rows),
            "Crosswalk assignment ID links do not cover all consolidated assignments.")
    unique([{"assignment_id": value} for value in linked_assignment_ids],
           ["assignment_id"], "Crosswalk assignment ID links")
    require(set(linked_assignment_ids) == set(assignment_by_id),
            "Crosswalk assignment IDs do not exactly match the consolidated assignment catalogue.")
    form_ids = {row["form_id"] for row in forms}
    unique(crosswalk_rows, ["species", "form_as_reported"], "Work-ability Aniimo form crosswalk")
    require(sum(row["assignment_rows"] for row in crosswalk_rows) == crosswalk["summary"]["assignment_rows"],
            "Crosswalk assignment-row total does not match its summary.")
    require(len(crosswalk_rows) == crosswalk["summary"]["unique_species_form_pairs"],
            "Crosswalk unique-pair total does not match its summary.")
    require(all(row["form_id"] in form_ids for row in crosswalk_rows if row["form_id"] is not None),
            "Crosswalk contains a form_id that does not exist in the Aniimo form catalogue.")
    require(all(row["form_id"] is None for row in crosswalk_rows if row["match_status"] in ("ambiguous", "no_catalogue_match")),
            "Unmatched or ambiguous crosswalk records must not carry a selected form_id.")
    require(all(row["form_id"] is not None for row in crosswalk_rows if row["match_status"] in ("exact_match", "suffix_normalized_match")),
            "Matched crosswalk records must carry a form_id.")
    for status, summary_key in [
        ("exact_match", "exact_matches"),
        ("suffix_normalized_match", "suffix_normalized_matches"),
        ("ambiguous", "ambiguous"),
        ("no_catalogue_match", "unmatched"),
    ]:
        require(sum(1 for row in crosswalk_rows if row["match_status"] == status) == crosswalk["summary"][summary_key],
                f"Crosswalk status total does not match summary for {status}.")

    form_skill_trait = load("data/aniimo/forms/form-skill-trait-identity-crosswalk.json")
    fs_records = form_skill_trait["records"]
    skill_ids = {row["skill_id"] for row in skills}
    trait_ids = {row["trait_id"] for row in traits}
    unique(fs_records, ["detail_record_id"], "Form-skill-trait crosswalk")
    require(all(row["related_form_id"] in form_ids for row in fs_records if row["related_form_id"] is not None),
            "Form-skill-trait crosswalk contains an unknown form ID.")
    require(all(link["skill_id"] in skill_ids for row in fs_records for link in row["skill_links"] if link["skill_id"] is not None),
            "Form-skill-trait crosswalk contains an unknown skill ID.")
    require(all(link["trait_id"] in trait_ids for row in fs_records for link in row["trait_links"] if link["trait_id"] is not None),
            "Form-skill-trait crosswalk contains an unknown trait ID.")
    require(all(link["skill_id"] is not None for row in fs_records for link in row["skill_links"]),
            "Form-skill-trait crosswalk has unresolved skill names.")
    require(all(link["trait_id"] is not None for row in fs_records for link in row["trait_links"]),
            "Form-skill-trait crosswalk has unresolved trait names.")
    require(len(fs_records) == form_skill_trait["summary"]["form_detail_records"],
            "Form-skill-trait crosswalk detail-record count does not match summary.")
    require(sum(len(row["skill_links"]) for row in fs_records) == form_skill_trait["summary"]["skill_links"],
            "Form-skill-trait crosswalk skill-link count does not match summary.")
    require(sum(len(row["trait_links"]) for row in fs_records) == form_skill_trait["summary"]["trait_links"],
            "Form-skill-trait crosswalk trait-link count does not match summary.")
    require(sum(1 for row in fs_records if row["related_form_id"] is not None) == form_skill_trait["summary"]["linked_form_ids"],
            "Form-skill-trait crosswalk linked-form count does not match summary.")

    wiki_index = load("data/aniimo/roster/official-wiki-index-entries-2026-12-03.json")["records"]
    wiki_entry_ids = {row["entry_id"] for row in wiki_index}
    for row in crosswalk_rows:
        require(all(entry_id in wiki_entry_ids for entry_id in row["official_wiki_entry_ids"]),
                f"Work-ability crosswalk has unknown Official Wiki entry ID for {row['species']}.")
        if row["roster_identity_status"] == "unique_species_name_match":
            require(len(row["official_wiki_entry_ids"]) == 1 and row["official_wiki_entry_id"] == row["official_wiki_entry_ids"][0],
                    f"Unique roster match is inconsistent for {row['species']}.")
        elif row["roster_identity_status"] in ("ambiguous_duplicate_name", "not_in_official_wiki_index"):
            require(row["official_wiki_entry_id"] is None,
                    f"Ambiguous or absent roster match must not select one entry for {row['species']}.")
    require(sum(1 for row in crosswalk_rows if row["roster_identity_status"] == "unique_species_name_match") == crosswalk["summary"]["roster_unique_matches"],
            "Crosswalk unique roster-match count does not match summary.")
    require(sum(1 for row in crosswalk_rows if row["roster_identity_status"] == "ambiguous_duplicate_name") == crosswalk["summary"]["roster_ambiguous_names"],
            "Crosswalk ambiguous roster-match count does not match summary.")
    require(sum(1 for row in crosswalk_rows if row["roster_identity_status"] == "not_in_official_wiki_index") == crosswalk["summary"]["roster_not_found"],
            "Crosswalk roster-not-found count does not match summary.")

    registry = load("data/homeland/dataset-registry.json")
    for item in registry["datasets"]:
        target = ROOT / item["path"]
        require(target.exists(), f"Homeland dataset registry path does not exist: {item['path']}")

    for facility in nav["facilities"]:
        overview = ROOT / facility["canonical_overview_path"]
        require(overview.is_file(), f"Facility overview page missing: {facility['canonical_overview_path']}")

    print(f"Integrity checks executed: {checks}.")
    if failures:
        print("\nINTEGRITY FAILURES:")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("Record counts, applicable primary keys, facility joins and production-graph references passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
