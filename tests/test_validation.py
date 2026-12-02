import json
import unittest
from pathlib import Path

from scripts.validate_data import normalize_section, validate_aniimo_detail_records, validate_json_files, validate_research_completion, validate_safari_patch_table, validate_skill_count_reconciliation, validate_status_values

ROOT = Path(__file__).resolve().parents[1]


class SkillSectionRegressionTests(unittest.TestCase):
    def test_all_current_and_legacy_sections_are_classified(self):
        cases = {
            "Combat": "combat",
            "Combat Skills": "combat",
            "Offensive Skills": "combat",
            "Innate": "innate",
            "Innate Skills": "innate",
            "Ultimate": "ultimate",
            "Ultimate Skills": "ultimate",
            "Traits": "trait",
            "Mobility": "mobility",
            "Legacy Combat": "legacy_combat",
            "Legacy Innate": "legacy_innate",
        }
        for heading, expected in cases.items():
            with self.subTest(heading=heading):
                self.assertEqual(normalize_section(heading), expected)

    def test_heading_normalization_is_whitespace_and_case_tolerant(self):
        self.assertEqual(normalize_section("  COMBAT   SKILLS "), "combat")

    def test_unknown_heading_fails_loudly_instead_of_silently_reclassifying(self):
        with self.assertRaises(ValueError):
            normalize_section("Unmapped New Section")


class RepositoryDataTests(unittest.TestCase):
    def test_repository_json_files_are_valid(self):
        self.assertEqual(validate_json_files(), [])

    def test_catalogue_scope_counts_are_not_double_counted(self):
        data = json.loads((ROOT / "data/catalogue-scope.json").read_text(encoding="utf-8"))
        counts = data["counts"]
        self.assertEqual(
            counts["base_forms_reported"] + counts["variant_forms_reported"],
            counts["expanded_catalogue_reported"],
        )
        self.assertNotEqual(
            counts["base_forms_reported"]
            + counts["variant_forms_reported"]
            + counts["guide_only_records_reported"],
            counts["expanded_catalogue_reported"],
        )

    def test_safari_community_table_and_totals_reconcile(self):
        data = json.loads((ROOT / "data/patch-history.json").read_text(encoding="utf-8"))
        safari = data["patches"][0]["changes"]["safari"]
        self.assertEqual(safari["status"], "PARTIALLY VERIFIED")
        self.assertEqual(safari["status_label"], "PROVISIONAL (Community-Verified)")
        self.assertEqual(len(safari["requirements_by_level"]), 14)
        self.assertEqual(safari["totals"]["pre_patch_safaris"], 116900)
        self.assertEqual(safari["totals"]["post_patch_safaris"], 90300)
        self.assertEqual(safari["totals"]["reduction_safaris"], 26600)
        self.assertEqual(validate_safari_patch_table(data), [])
        self.assertIsNone(safari["compensation"]["progression_compensation"]["exact_per_level_mail_payout_formula"])
        self.assertEqual(safari["compensation"]["progression_compensation"]["tracking_label"], "PENDING IN-GAME SCREENSHOT")
        self.assertEqual(safari["compensation"]["maintenance_reward"]["quantity"], 500)
        patch = data["patches"][0]["changes"]
        self.assertIsNone(patch["pathfinder"]["affected_trainers"])
        self.assertIsNone(patch["pathfinder"]["replacement_round_levels"])

    def test_safari_validator_detects_wrong_post_patch_total(self):
        data = json.loads((ROOT / "data/patch-history.json").read_text(encoding="utf-8"))
        data["patches"][0]["changes"]["safari"]["requirements_by_level"][0]["post_patch_safaris"] += 1
        errors = validate_safari_patch_table(data)
        self.assertTrue(any("difference does not reconcile" in error for error in errors))
        self.assertTrue(any("post-patch total does not reconcile" in error for error in errors))

    def test_safari_validator_rejects_fabricated_mail_formula(self):
        data = json.loads((ROOT / "data/patch-history.json").read_text(encoding="utf-8"))
        data["patches"][0]["changes"]["safari"]["compensation"]["progression_compensation"]["exact_per_level_mail_payout_formula"] = 123
        errors = validate_safari_patch_table(data)
        self.assertTrue(any("must remain unknown" in error for error in errors))

    def test_nested_invalid_status_is_detected(self):
        self.assertTrue(validate_status_values({"source": {"status": "MAYBE"}}))
        self.assertEqual(validate_status_values({"source": {"status": "VERIFIED"}}), [])

    def test_source_count_conflicts_are_preserved_without_forcing_totals(self):
        data = json.loads((ROOT / "data/aniimo-database-source-inventory.json").read_text(encoding="utf-8"))
        counts = {row["source_id"]: row for row in data["catalogue_counts"]}
        self.assertEqual(counts["aniimoplay-aniidex-2026-11-02"]["expanded_total"], 265)
        self.assertEqual(counts["aniimoverse-aniilog-2026-08-26"]["forms"], 277)
        self.assertNotEqual(
            counts["aniimoplay-aniidex-2026-11-02"]["expanded_total"],
            counts["aniimoverse-aniilog-2026-08-26"]["forms"],
        )
        skills = data["skill_counts"]
        self.assertEqual(skills[0]["total_skill_records"], 355)
        self.assertEqual(skills[1]["total_skill_count_displayed"], 605)
        self.assertEqual(skills[1]["status"], "PARTIALLY VERIFIED")
        self.assertIn("disjoint", skills[0]["interpretation"].lower())
        self.assertIn("assignment", skills[1]["interpretation"].lower())


    def test_skill_count_units_and_section_categories_reconcile_without_forcing_one_total(self):
        data = json.loads((ROOT / "data/skill-count-reconciliation.json").read_text(encoding="utf-8"))
        self.assertEqual(data["overall_status"], "CONFLICTING EVIDENCE")
        self.assertIsNone(data["canonical_total"])
        self.assertEqual(validate_skill_count_reconciliation(data), [])
        named = next(row for row in data["source_claims"] if row["source_id"] == "aniimoverse-dedicated-skill-catalogue")
        self.assertEqual(named["breakdown"], {"combat": 282, "ultimate": 53, "innate": 20})
        self.assertEqual(sum(named["breakdown"].values()), 355)
        crosswalk = next(row for row in data["crosswalks"] if row["id"] == "355-named-records-vs-605-assignments")
        self.assertLess(crosswalk["calculation"]["absolute_average_difference"], 0.01)

    def test_skill_count_validator_detects_a_reclassified_ultimate_subset(self):
        data = json.loads((ROOT / "data/skill-count-reconciliation.json").read_text(encoding="utf-8"))
        data["source_claims"][0]["breakdown"]["ultimate"] = 0
        errors = validate_skill_count_reconciliation(data)
        self.assertTrue(any("disjoint 282 Combat + 53 Ultimate + 20 Innate" in error for error in errors))

    def test_bubbeep_record_and_coverage_are_separate_from_verification_quality(self):
        records = json.loads((ROOT / "data/aniimo-detail-records.json").read_text(encoding="utf-8"))
        bubbeep = next(row for row in records["records"] if row["name"] == "Bubbeep")
        self.assertEqual(bubbeep["status"], "CONFLICTING EVIDENCE")
        self.assertEqual(sum(bubbeep["stats"]["base_stats"].values()), 450)
        self.assertEqual(len(bubbeep["skills"]), 3)
        self.assertEqual(bubbeep["resonance_training"]["stage_count"], 7)
        self.assertEqual(bubbeep["resonance_training"]["level_count"], 21)
        self.assertEqual(bubbeep["skills"][0]["status"], "CONFLICTING EVIDENCE")
        self.assertEqual(bubbeep["skills"][2]["status"], "CONFLICTING EVIDENCE")
        self.assertEqual(bubbeep["research_progression"]["total_milestones"], 16)
        self.assertEqual(bubbeep["research_progression"]["total_points"], 160)
        self.assertEqual(sum(goal["total_points"] for goal in bubbeep["research_progression"]["goals"]), 160)
        self.assertEqual(len(bubbeep["field_notes"]), 2)
        self.assertEqual([stage["unlock"] for stage in bubbeep["resonance_training"]["stages"]][1:], [
            "Aniimo level 25", "Aniimo level 35", "Aniimo level 45",
            "Aniimo level 50", "Aniimo level 55", "Aniimo level 60"
        ])
        coverage = json.loads((ROOT / "data/research-completion.json").read_text(encoding="utf-8"))
        self.assertEqual(coverage["metric_policy"]["numerator"], 5)
        self.assertEqual(coverage["metric_policy"]["denominator"], 265)
        self.assertEqual(coverage["metric_policy"]["percent"], 1.89)
        self.assertEqual(coverage["measured_coverage"]["detailed_records_by_status"]["CONFLICTING EVIDENCE"], 3)
        self.assertEqual(coverage["measured_coverage"]["aniilog_index_source_rows_transcribed"], 124)

    def test_reefish_record_preserves_full_profile_and_source_conflicts(self):
        data = json.loads((ROOT / "data/aniimo-detail-records.json").read_text(encoding="utf-8"))
        reefish = next(row for row in data["records"] if row["name"] == "Reefish")
        self.assertEqual(reefish["status"], "CONFLICTING EVIDENCE")
        self.assertEqual(sum(reefish["stats"]["base_stats"].values()), 453)
        self.assertEqual(reefish["base_magic_attack"], 66)
        self.assertEqual(len(reefish["skills"]), 3)
        self.assertEqual([skill["section"] for skill in reefish["skills"]], ["combat", "combat", "innate"])
        self.assertEqual(reefish["resonance_training"]["stage_count"], 7)
        self.assertEqual(reefish["resonance_training"]["level_count"], 21)
        self.assertEqual([stage["unlock"] for stage in reefish["resonance_training"]["stages"]][1:], [
            "Aniimo level 25", "Aniimo level 35", "Aniimo level 45",
            "Aniimo level 50", "Aniimo level 55", "Aniimo level 60"
        ])
        self.assertEqual(reefish["research_progression"]["total_milestones"], 16)
        self.assertEqual(reefish["research_progression"]["total_points"], 160)
        self.assertEqual(len(reefish["field_notes"]), 1)
        self.assertGreaterEqual(len(reefish["sources"]), 5)
        self.assertEqual(validate_aniimo_detail_records(data), [])

    def test_research_completion_validator_rejects_stale_coverage(self):
        completion = json.loads((ROOT / "data/research-completion.json").read_text(encoding="utf-8"))
        records = json.loads((ROOT / "data/aniimo-detail-records.json").read_text(encoding="utf-8"))
        self.assertEqual(validate_research_completion(completion, records), [])
        broken = json.loads(json.dumps(completion))
        broken["metric_policy"]["numerator"] = 4
        broken["metric_policy"]["percent"] = 1.51
        errors = validate_research_completion(broken, records)
        self.assertTrue(any("numerator" in error for error in errors))
        self.assertTrue(any("percent" in error for error in errors))

    def test_operational_homeland_labels_do_not_use_research_status_key(self):
        data = json.loads((ROOT / "data/homeland-production-economy.json").read_text(encoding="utf-8"))
        self.assertEqual(validate_status_values(data), [])
        def contains_key(value, key):
            if isinstance(value, dict):
                return key in value or any(contains_key(child, key) for child in value.values())
            if isinstance(value, list):
                return any(contains_key(child, key) for child in value)
            return False
        self.assertTrue(contains_key(data, "availability_status"))
        self.assertTrue(contains_key(data, "gate_status"))
        self.assertTrue(contains_key(data, "listing_status"))

    def test_whisperwake_roster_keeps_14_named_trainers_separate_from_13_markers(self):
        data = json.loads((ROOT / "data/pathfinder-whisperwake-roster.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["trainers"]), 14)
        self.assertEqual(data["marker_reconciliation"]["named_trainers"], 14)
        self.assertEqual(data["marker_reconciliation"]["pathfinder_challenge_markers"], 13)
        self.assertEqual(data["post_november_26_update"]["status"], "BLOCKED")
        self.assertIsNone(data["post_november_26_update"]["revised_round_levels"])

    def test_dreamfoam_badge_requirements_do_not_claim_challenge_names(self):
        data = json.loads((ROOT / "data/pathfinder-whisperwake-baseline.json").read_text(encoding="utf-8"))
        legendary = data["legendary_challenges"]
        self.assertEqual(len(legendary["dreamfoam_ode_badge_requirements"]), 4)
        self.assertEqual(legendary["reward_title"], "Poet")
        self.assertIsNone(legendary["individual_challenge_names"])
        self.assertEqual(legendary["status"], "BLOCKED")


    def test_whisperwake_marker_distribution_has_current_client_file_crosscheck(self):
        data = json.loads((ROOT / "data/pathfinder-whisperwake-roster.json").read_text(encoding="utf-8"))
        marker = data["marker_reconciliation"]
        crosscheck = marker["independent_map_count_crosscheck"]
        self.assertEqual(crosscheck["map_pathfinder_challenge_markers"], 13)
        self.assertEqual(sum(crosscheck["distribution"].values()), 13)
        self.assertEqual(crosscheck["distribution"], {
            "Crescent Bay": 8,
            "Rosy Mirelands": 2,
            "Wildwater Gorge": 2,
            "Cloudreach Falls": 1,
        })
        self.assertEqual(crosscheck["status"], "PARTIALLY VERIFIED")
        self.assertEqual(marker["named_trainers"], 14)
        self.assertEqual(marker["status"], "CONFLICTING EVIDENCE")

    def test_crescent_bay_three_legendary_challenges_are_separate_from_four_badge_requirements(self):
        data = json.loads((ROOT / "data/crescent-bay-legendary-audit.json").read_text(encoding="utf-8"))
        audit = data["legendary_challenge_audit"]
        self.assertEqual(len(data["badge"]["requirements"]), 4)
        self.assertEqual(audit["individual_challenge_count_reported"], 3)
        self.assertEqual(audit["individual_challenges_identified"], 0)
        self.assertEqual(audit["count_evidence_status"], "PARTIALLY VERIFIED")
        self.assertEqual(audit["status"], "BLOCKED")
        self.assertEqual(audit["names"], [])
        self.assertTrue(any(source["source_id"] == "sargeeva-aniimo-badges-dreamfoam-2026-10-30" for source in data["sources"]))

    def test_aniilog_index_has_124_rows_with_separate_source_scopes(self):
        data = json.loads((ROOT / "data/aniilog-species-index.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["rows"]), 124)
        self.assertEqual(data["counts"]["numbered_main_roster"], 86)
        self.assertEqual(data["counts"]["whisperwake_roster"], 29)
        self.assertEqual(data["counts"]["special_or_additional_roster"], 9)
        self.assertEqual(
            data["counts"]["numbered_main_roster"]
            + data["counts"]["whisperwake_roster"]
            + data["counts"]["special_or_additional_roster"],
            124,
        )

    def test_detailed_record_skill_sections_are_all_classified(self):
        data = json.loads((ROOT / "data/aniimo-detail-records.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["records"]), 4)
        record = data["records"][0]
        self.assertEqual(record["name"], "Coraliz")
        self.assertEqual(len(record["skills"]), 5)
        self.assertEqual({skill["section"] for skill in record["skills"]}, {"combat", "innate", "ultimate"})
        for skill in record["skills"]:
            self.assertEqual(normalize_section(skill["section"]), skill["section"])
        self.assertIsNone(record["stats"]["base_stats"])
        self.assertEqual(record["stats"]["observed_snapshots"][0]["level"], 60)
        self.assertEqual(record["resonance_training"]["stage_count"], 7)
        self.assertEqual(record["resonance_training"]["level_count"], 21)

    def test_emberpup_detail_record_keeps_base_stats_and_level_projection_separate(self):
        data = json.loads((ROOT / "data/aniimo-detail-records.json").read_text(encoding="utf-8"))
        record = next(item for item in data["records"] if item["name"] == "Emberpup")
        self.assertEqual(record["stats"]["base_stats"]["hp"], 67)
        self.assertEqual(record["stats"]["base_stats"]["break"], 40)
        self.assertEqual(record["stats"]["observed_snapshots"][0]["level"], 60)
        self.assertEqual(len(record["forms"]), 4)
        self.assertEqual(len(record["skills"]), 4)
        self.assertEqual(record["resonance_training"]["level_count"], 21)


    def test_gachapus_record_preserves_source_conflicts_and_full_progression(self):
        data = json.loads((ROOT / "data/aniimo-detail-records.json").read_text(encoding="utf-8"))
        record = next(row for row in data["records"] if row["name"] == "Gachapus")
        self.assertEqual(record["status"], "CONFLICTING EVIDENCE")
        self.assertEqual(sum(record["stats"]["base_stats"].values()), 506)
        self.assertEqual(len(record["skills"]), 6)
        self.assertEqual([skill["section"] for skill in record["skills"]].count("combat"), 4)
        self.assertEqual([skill["section"] for skill in record["skills"]].count("innate"), 1)
        self.assertEqual([skill["section"] for skill in record["skills"]].count("ultimate"), 1)
        self.assertEqual(record["skills"][-1]["name"], "Super Jackpot")
        self.assertEqual(record["skills"][-1]["status"], "CONFLICTING EVIDENCE")
        self.assertEqual(record["resonance_training"]["stage_count"], 7)
        self.assertEqual(record["resonance_training"]["level_count"], 21)
        self.assertEqual(record["research_progression"]["total_milestones"], 15)
        self.assertEqual(record["research_progression"]["total_points"], 180)
        self.assertEqual(sum(goal["total_points"] for goal in record["research_progression"]["goals"]), 180)
        self.assertEqual(len(record["field_notes"]), 3)
        self.assertTrue(any(source["source_type"] == "official_wiki" for source in record["sources"]))
        self.assertTrue(any("80%" in record["traits"][0]["effect"] for _ in [0]))

    def test_detail_source_type_vocabulary_is_enforced(self):
        data = json.loads((ROOT / "data/aniimo-detail-records.json").read_text(encoding="utf-8"))
        schema = json.loads((ROOT / "schemas/source-record.schema.json").read_text(encoding="utf-8"))
        self.assertIn("official_wiki", schema["properties"]["source_type"]["enum"])
        data["records"][-1]["sources"][0]["source_type"] = "unknown_source_kind"
        errors = validate_aniimo_detail_records(data)
        self.assertTrue(any("unclassified source_type" in error for error in errors))

    def test_detailed_aniimo_records_pass_structural_validation(self):
        data = json.loads((ROOT / "data/aniimo-detail-records.json").read_text(encoding="utf-8"))
        self.assertEqual(validate_aniimo_detail_records(data), [])

    def test_unclassified_detailed_skill_section_fails_validation(self):
        data = json.loads((ROOT / "data/aniimo-detail-records.json").read_text(encoding="utf-8"))
        data["records"][0]["skills"][0]["section"] = "utility"
        errors = validate_aniimo_detail_records(data)
        self.assertTrue(any("unclassified section" in error for error in errors))


    def test_whisperwake_independent_guide_crosscheck_is_historical_only(self):
        data = json.loads((ROOT / "data/pathfinder-whisperwake-roster.json").read_text(encoding="utf-8"))
        guide = next(source for source in data["sources"] if source["source_id"] == "aniimoguide-whisperwake-pathfinder-crosscheck-2026-11-02")
        self.assertEqual(guide["published_on"], "2026-11-02")
        self.assertEqual(guide["status"], "PARTIALLY VERIFIED")
        self.assertIn("pre-november-26", guide["limitations"].lower())
        self.assertEqual(data["marker_reconciliation"]["independent_trainer_count_crosscheck"]["aniimoguide_whisperwake_category_count"], 14)
        post = data["post_november_26_update"]
        self.assertEqual(post["status"], "BLOCKED")
        self.assertEqual(post["official_notice_url"], "https://www.aniimo.com/newslist/detail/100312")
        self.assertIsNone(post["affected_trainers"])
        self.assertIsNone(post["revised_round_levels"])
        self.assertIn("historical baseline", post["evidence_rule"])

if __name__ == "__main__":
    unittest.main()
