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
ALLOWED_SOURCE_TYPES = {
    "official_notice", "official_client", "official_mail", "official_wiki",
    "community_database", "community_guide", "community_map", "player_report",
    "project_archive",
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



def validate_aniimo_detail_records(payload: object, label: str = "Aniimo detail records") -> list[str]:
    """Validate the dependency-free structural contract for detailed Aniimo rows."""
    errors: list[str] = []
    if not isinstance(payload, dict) or not isinstance(payload.get("records"), list):
        return [f"{label}: expected an object containing a records array"]

    allowed_scopes = {"base", "regional_variant", "prismana_variant", "combat_form", "other_variant", "guide_only"}
    allowed_sections = {"combat", "ultimate", "innate"}
    for index, record in enumerate(payload["records"]):
        prefix = f"{label}: record[{index}]"
        if not isinstance(record, dict):
            errors.append(f"{prefix} must be an object")
            continue
        for key in ("record_id", "name", "scope", "status", "elements", "stats", "skills", "sources"):
            if key not in record:
                errors.append(f"{prefix} missing {key}")
        if record.get("scope") not in allowed_scopes:
            errors.append(f"{prefix} has invalid scope {record.get('scope')!r}")
        if record.get("status") not in ALLOWED_STATUSES:
            errors.append(f"{prefix} has invalid status {record.get('status')!r}")

        stats = record.get("stats")
        if not isinstance(stats, dict) or "base_stats" not in stats or not isinstance(stats.get("observed_snapshots"), list):
            errors.append(f"{prefix} stats must separate base_stats from observed_snapshots")

        skills = record.get("skills")
        if not isinstance(skills, list):
            errors.append(f"{prefix} skills must be an array")
        else:
            for skill_index, skill in enumerate(skills):
                skill_prefix = f"{prefix} skill[{skill_index}]"
                if not isinstance(skill, dict):
                    errors.append(f"{skill_prefix} must be an object")
                    continue
                if skill.get("section") not in allowed_sections:
                    errors.append(f"{skill_prefix} has unclassified section {skill.get('section')!r}")
                if not skill.get("name") or not skill.get("description"):
                    errors.append(f"{skill_prefix} requires name and description")
                if skill.get("status") not in ALLOWED_STATUSES:
                    errors.append(f"{skill_prefix} has invalid status {skill.get('status')!r}")

        sources = record.get("sources")
        if not isinstance(sources, list) or not sources:
            errors.append(f"{prefix} requires at least one provenance source")
        else:
            for source_index, source in enumerate(sources):
                source_prefix = f"{prefix} source[{source_index}]"
                if not isinstance(source, dict):
                    errors.append(f"{source_prefix} must be an object")
                    continue
                for key in ("source_id", "url", "source_type", "accessed_on", "status"):
                    if key not in source:
                        errors.append(f"{source_prefix} missing {key}")
                if source.get("status") not in ALLOWED_STATUSES:
                    errors.append(f"{source_prefix} has invalid status {source.get('status')!r}")
                if source.get("source_type") not in ALLOWED_SOURCE_TYPES:
                    errors.append(f"{source_prefix} has unclassified source_type {source.get('source_type')!r}")

        training = record.get("resonance_training")
        if isinstance(training, dict):
            stages = training.get("stages", [])
            if training.get("stage_count") != len(stages):
                errors.append(f"{prefix} Resonance Training stage_count does not match stages")
            actual_levels = sum(len(stage.get("level_rewards", [])) for stage in stages if isinstance(stage, dict))
            if training.get("level_count") != actual_levels:
                errors.append(f"{prefix} Resonance Training level_count does not match level_rewards")
    return errors


def validate_research_completion(completion: object, detail_records: object, label: str = "Research completion") -> list[str]:
    """Keep detailed-record coverage synchronized with the actual record dataset."""
    errors: list[str] = []
    if not isinstance(completion, dict):
        return [f"{label}: expected an object"]
    if not isinstance(detail_records, dict) or not isinstance(detail_records.get("records"), list):
        return [f"{label}: detailed Aniimo records dataset is missing or malformed"]
    records = detail_records["records"]
    policy = completion.get("metric_policy")
    measured = completion.get("measured_coverage")
    if not isinstance(policy, dict) or not isinstance(measured, dict):
        return [f"{label}: metric_policy and measured_coverage must be objects"]
    count = len(records)
    denominator = policy.get("denominator")
    if not isinstance(denominator, int) or denominator <= 0:
        return [f"{label}: denominator must be a positive integer"]
    expected_percent = round(count / denominator * 100, 2)
    if policy.get("numerator") != count:
        errors.append(f"{label}: numerator {policy.get('numerator')!r} does not match {count} detailed records")
    if measured.get("detailed_aniimo_records_created") != count:
        errors.append(f"{label}: detailed_aniimo_records_created does not match {count} detailed records")
    if measured.get("expanded_catalogue_target") != denominator:
        errors.append(f"{label}: expanded catalogue target does not match metric denominator")
    if policy.get("percent") != expected_percent:
        errors.append(f"{label}: percent {policy.get('percent')!r} does not match calculated {expected_percent}")
    if measured.get("detailed_record_coverage_percent") != expected_percent:
        errors.append(f"{label}: measured detailed-record percent does not match calculated {expected_percent}")
    actual_status_counts: dict[str, int] = {}
    for record in records:
        if isinstance(record, dict):
            status = record.get("status")
            actual_status_counts[status] = actual_status_counts.get(status, 0) + 1
    tracked = measured.get("detailed_records_by_status")
    if not isinstance(tracked, dict):
        errors.append(f"{label}: detailed_records_by_status must be an object")
    else:
        tracked_nonzero = {key: value for key, value in tracked.items() if value}
        if tracked_nonzero != actual_status_counts:
            errors.append(f"{label}: detailed record status counts do not match the structured records")
    return errors


def validate_safari_patch_table(payload: object, label: str = "Safari patch table") -> list[str]:
    """Validate the provisional Lv. 41–54 community table and keep mail payout unknown."""
    errors: list[str] = []
    try:
        safari = payload["patches"][0]["changes"]["safari"]
    except (TypeError, KeyError, IndexError):
        return [f"{label}: missing patch Safari section"]
    rows = safari.get("requirements_by_level")
    if not isinstance(rows, list) or len(rows) != 14:
        return [f"{label}: expected exactly 14 rows for levels 41–54"]
    if safari.get("status") != "PARTIALLY VERIFIED":
        errors.append(f"{label}: formal status must remain PARTIALLY VERIFIED")
    if safari.get("status_label") != "PROVISIONAL (Community-Verified)":
        errors.append(f"{label}: missing provisional community status label")
    expected_levels = list(range(41, 55))
    if [row.get("level") for row in rows] != expected_levels:
        errors.append(f"{label}: levels must be contiguous from 41 through 54")
    pre_total = post_total = 0
    cumulative = safari.get("totals", {}).get("post_patch_cumulative_at_level_40")
    for row in rows:
        pre = row.get("pre_patch_safaris")
        post = row.get("post_patch_safaris")
        difference = row.get("difference_safaris")
        if not all(isinstance(value, int) for value in (pre, post, difference)):
            errors.append(f"{label}: level {row.get('level')} has non-integer requirements")
            continue
        if difference != post - pre:
            errors.append(f"{label}: level {row.get('level')} difference does not reconcile")
        pre_total += pre
        post_total += post
        cumulative += post
        if row.get("post_patch_cumulative_safaris") != cumulative:
            errors.append(f"{label}: level {row.get('level')} cumulative total does not reconcile")
    totals = safari.get("totals", {})
    if pre_total != totals.get("pre_patch_safaris"):
        errors.append(f"{label}: pre-patch total does not reconcile")
    if post_total != totals.get("post_patch_safaris"):
        errors.append(f"{label}: post-patch total does not reconcile")
    if post_total - pre_total != -totals.get("reduction_safaris"):
        errors.append(f"{label}: total reduction does not reconcile")
    progression = safari.get("compensation", {}).get("progression_compensation", {})
    if progression.get("exact_per_level_mail_payout_formula") is not None:
        errors.append(f"{label}: exact mail payout formula must remain unknown pending screenshot")
    if progression.get("tracking_label") != "PENDING IN-GAME SCREENSHOT":
        errors.append(f"{label}: mail payout evidence gap must remain explicitly pending")
    maintenance = safari.get("compensation", {}).get("maintenance_reward", {})
    if maintenance.get("item") != "Glimmer" or maintenance.get("quantity") != 500:
        errors.append(f"{label}: 500 Glimmer maintenance reward must remain separately recorded")
    return errors



def validate_skill_count_reconciliation(payload: object, label: str = "skill count reconciliation") -> list[str]:
    """Keep named skills, skill IDs and Aniimo-skill assignments as separate units."""
    errors: list[str] = []
    if not isinstance(payload, dict):
        return [f"{label}: expected an object"]
    if payload.get("overall_status") not in ALLOWED_STATUSES:
        errors.append(f"{label}: invalid overall status")
    if payload.get("canonical_total") is not None:
        errors.append(f"{label}: do not collapse source-specific skill units into one canonical total")
    claims = payload.get("source_claims")
    if not isinstance(claims, list):
        return errors + [f"{label}: source_claims must be an array"]
    by_id = {}
    for claim in claims:
        if not isinstance(claim, dict):
            errors.append(f"{label}: source claim must be an object")
            continue
        source_id = claim.get("source_id")
        if source_id in by_id:
            errors.append(f"{label}: duplicate source_id {source_id!r}")
        by_id[source_id] = claim
        breakdown = claim.get("breakdown")
        if isinstance(breakdown, dict):
            total = sum(value for value in breakdown.values() if isinstance(value, int))
            if total != claim.get("breakdown_total") or total != claim.get("displayed_total"):
                errors.append(f"{label}: {source_id} breakdown does not reconcile to displayed_total")
    named = by_id.get("aniimoverse-dedicated-skill-catalogue", {})
    if named.get("displayed_total") != 355 or named.get("breakdown") != {"combat": 282, "ultimate": 53, "innate": 20}:
        errors.append(f"{label}: 355 catalogue must retain disjoint 282 Combat + 53 Ultimate + 20 Innate sections")
    assignments = by_id.get("aniimoverse-aniilog-header", {})
    historical = by_id.get("aniimocodes-459-historical-assignments", {})
    if assignments.get("displayed_total") != 605 or assignments.get("scope_aniimo_count") != 124:
        errors.append(f"{label}: 605 header scope must remain 124 Aniimo")
    if historical.get("displayed_total") != 459 or historical.get("scope_aniimo_count") != 94:
        errors.append(f"{label}: historical 459 assignment baseline must remain 94 Aniimo")
    if isinstance(assignments.get("scope_aniimo_count"), int) and isinstance(historical.get("scope_aniimo_count"), int):
        current_average = assignments["displayed_total"] / assignments["scope_aniimo_count"]
        historical_average = historical["displayed_total"] / historical["scope_aniimo_count"]
        if abs(current_average - historical_average) >= 0.01:
            errors.append(f"{label}: assignment-per-Aniimo averages no longer support the provisional unit crosswalk")
    tools = by_id.get("aniimotools-384-combat-abilities", {})
    wiki = by_id.get("aniimowiki-385-skill-ids", {})
    if tools.get("displayed_total") != 384 or wiki.get("displayed_total") != 385:
        errors.append(f"{label}: preserve the 384/385 source-specific identifier counts")
    if (tools.get("breakdown") or {}).get("physical") != (wiki.get("breakdown") or {}).get("physical") or (tools.get("breakdown") or {}).get("magical") != (wiki.get("breakdown") or {}).get("magical"):
        errors.append(f"{label}: Physical/Magical school counts should remain aligned across the 384/385 sources")
    if (wiki.get("breakdown") or {}).get("support", 0) - (tools.get("breakdown") or {}).get("support", 0) != 1:
        errors.append(f"{label}: the known one-record Support discrepancy changed")
    crosswalks = {row.get("id"): row for row in payload.get("crosswalks", []) if isinstance(row, dict)}
    if crosswalks.get("355-named-records-vs-605-assignments", {}).get("status") != "PARTIALLY VERIFIED":
        errors.append(f"{label}: 355/605 unit interpretation must remain PARTIALLY VERIFIED")
    if crosswalks.get("384-vs-385-skill-identifiers", {}).get("status") != "CONFLICTING EVIDENCE":
        errors.append(f"{label}: 384/385 Support-ID mismatch must remain CONFLICTING EVIDENCE")
    if not any(("Do not treat Combat, Ultimate and Innate" in rule) or ("Keep Combat, Ultimate and Innate section labels separate" in rule) for rule in payload.get("extraction_rules", [])):
        errors.append(f"{label}: preserve section-versus-school classification rule")
    return errors


def validate_json_files(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    loaded_payloads: dict[str, object] = {}
    for path in sorted(root.rglob("*.json")):
        if ".git" in path.parts:
            continue
        try:
            with path.open(encoding="utf-8") as stream:
                payload = json.load(stream)
            loaded_payloads[path.name] = payload
            errors.extend(validate_status_values(payload, str(path)))
            if path.name == "aniimo-detail-records.json":
                errors.extend(validate_aniimo_detail_records(payload, str(path)))
            if path.name == "patch-history.json":
                errors.extend(validate_safari_patch_table(payload, str(path)))
            if path.name == "skill-count-reconciliation.json":
                errors.extend(validate_skill_count_reconciliation(payload, str(path)))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path}: {exc}")
    if "research-completion.json" in loaded_payloads or "aniimo-detail-records.json" in loaded_payloads:
        errors.extend(validate_research_completion(loaded_payloads.get("research-completion.json"), loaded_payloads.get("aniimo-detail-records.json")))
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
