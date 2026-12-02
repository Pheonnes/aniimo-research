import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class HomelandFacilityCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/homeland-facility-function-catalog.json").read_text(encoding="utf-8"))

    def test_functional_family_and_component_counts_are_distinct(self):
        self.assertEqual(len(self.data["facilities"]), 29)
        self.assertEqual(len(self.data["named_components"]), 30)
        self.assertEqual(self.data["scope_reconciliation"]["recipe_bearing_families"], 23)
        self.assertEqual(self.data["scope_reconciliation"]["functional_family_breakdown"], {
            "materials_production": 9,
            "materials_processing": 12,
            "item_production": 2,
            "auxiliary_facilities": 5,
            "aniimo_facilities": 1,
        })

    def test_all_family_group_memberships_reconcile(self):
        groups = self.data["facility_groups"]
        self.assertEqual(sum(group["count"] for group in groups), 29)
        ids = [facility_id for group in groups for facility_id in group["facility_ids"]]
        self.assertEqual(len(ids), 29)
        self.assertEqual(len(set(ids)), 29)
        self.assertEqual(set(ids), {facility["facility_id"] for facility in self.data["facilities"]})

    def test_recipe_bearing_rows_reconcile_without_mixing_units(self):
        rows = [f["facility_recipe_rows"] for f in self.data["facilities"] if f["facility_recipe_rows"] is not None]
        self.assertEqual(len(rows), 23)
        self.assertEqual(sum(rows), 263)
        self.assertEqual(self.data["recipe_count_context"]["wikily_unique_recipe_cards"], 201)
        self.assertEqual(self.data["recipe_count_context"]["aniimoverse_headline_formulas"], 783)
        self.assertEqual(self.data["recipe_count_context"]["aniimoverse_body_formulas"], 640)

    def test_generator_and_power_pole_have_different_worker_roles(self):
        generator = next(c for c in self.data["named_components"] if c["component_id"] == "crackle-generator")
        pole = next(c for c in self.data["named_components"] if c["component_id"] == "crackle-power-pole")
        self.assertIn("Lightning", generator["component_role"])
        self.assertIn("no separate worker", pole["component_role"].lower())

    def test_storage_is_a_hauling_auxiliary_and_not_a_recipe_facility(self):
        storage = next(f for f in self.data["facilities"] if f["facility_id"] == "storage-unit")
        self.assertEqual(storage["category"], "Auxiliary Facilities")
        self.assertEqual(storage["required_abilities"], ["Hauling"])
        self.assertEqual(storage["facility_recipe_rows"], None)

    def test_electric_mode_membership_is_explicit(self):
        power = self.data["power_system"]
        self.assertEqual(power["eligible_facility_count"], 16)
        self.assertEqual(len(power["eligible_facility_ids"]), 16)
        self.assertIn("crackle-power-network", {f["facility_id"] for f in self.data["facilities"]})
        self.assertNotIn("farmland", power["eligible_facility_ids"])
        self.assertNotIn("woodland", power["eligible_facility_ids"])

    def test_personality_bonus_mapping_covers_19_families(self):
        mapping = self.data["personality_bonus"]["mapping"]
        names = [name for group in mapping.values() for name in group]
        self.assertEqual(len(names), 19)
        self.assertEqual(len(set(names)), 19)
        self.assertEqual(self.data["personality_bonus"]["facilities_with_bonus"], 19)

    def test_environmental_count_conflict_is_preserved(self):
        env = self.data["environment_rule_inventory"]
        self.assertEqual(env["status"], "CONFLICTING EVIDENCE")
        self.assertNotEqual(env["heat_summary_count"], len(env["heat_table_outputs"]))
        self.assertNotEqual(env["cooling_summary_count"], len(env["cooling_table_outputs"]))
        self.assertNotEqual(env["sunlamp_summary_count"], len(env["sunlamp_table_outputs"]))

    def test_source_membership_conflict_is_explicit(self):
        scope = self.data["scope_reconciliation"]["source_membership"]
        self.assertIn("Storage Unit", scope["aniimoverse"]["auxiliary_families"])
        self.assertIn("Storage Unit", scope["aniimoguide"]["omitted_from_29_name_list"])
        self.assertIn("Crackle Power Pole", scope["aniimoguide"]["non_recipe_entries"])

    def test_recipe_count_units_are_kept_source_specific(self):
        counts = self.data["recipe_count_context"]
        self.assertEqual(counts["aniimoguide_facility_recipe_rows"], 262)
        self.assertEqual(counts["aniimoplay_facility_recipe_rows"], 262)
        self.assertEqual(counts["metabot_facility_recipe_rows"], 263)
        self.assertEqual(counts["aniimocamp_recipe_method_rows"], 385)
        self.assertIn("Captain Spud", counts["reconciliation"])
        self.assertIn("normal and Electric", counts["normalized_units"])

    def test_farmland_water_ability_conflict_is_preserved(self):
        farmland = next(f for f in self.data["facilities"] if f["facility_id"] == "farmland")
        evidence = farmland["formula_ability_evidence"]
        self.assertIn("Water", evidence["facility_guide_ability_list"])
        self.assertFalse(evidence["metabot_formula_rows_show_water"])
        self.assertIn("Ability Distribution", evidence["conflict"])

    def test_species_gated_outputs_include_newer_facility_outputs(self):
        starfall = next(f for f in self.data["facilities"] if f["facility_id"] == "starfall-hammock")
        tide = next(f for f in self.data["facilities"] if f["facility_id"] == "tidewhisper-sandcastle")
        self.assertIn("Gold-Speck Cap", starfall["output_examples"])
        self.assertIn("Sweet Cone", tide["output_examples"])
        self.assertEqual(len(self.data["environment_rule_inventory"]["species_gated_outputs"]), 9)

    def test_climate_and_power_rules_keep_source_boundaries(self):
        climate = self.data["environment_rule_inventory"]["range_and_overlap"]
        power = self.data["power_system"]
        self.assertIn("9×9", climate["range"])
        self.assertEqual(power["range_rules"]["generator"], "11×11 area")
        self.assertEqual(power["range_rules"]["power_pole"], "7×7 area")
        self.assertEqual(power["generator_output_watts_by_level"], [600, 800, 1000, 1200, 1500])

    def test_mine_outputs_do_not_conflate_mineral_sand(self):
        mine = next(f for f in self.data["facilities"] if f["facility_id"] == "mine")
        self.assertIn("Silver Ore", mine["output_examples"])
        self.assertNotIn("Mineral Sand", mine["output_examples"])
        self.assertIsNone(mine["unresolved_input_question"])
        self.assertEqual(mine["byproducts"][0]["item"], "Mineral Sand")
        self.assertIn("Dirt Mound", mine["byproducts"][0]["source"])

    def test_e_mode_has_fixed_time_and_still_needs_hauling(self):
        power = self.data["power_system"]
        self.assertTrue(power["e_mode_time_model"]["fixed_time"])
        self.assertTrue(power["e_mode_time_model"]["hauling_still_required"])
        self.assertEqual(power["generator_level_details"][4]["lightning_level_for_full_output"], 3)
        self.assertEqual(len(power["eligible_facility_ids"]), 16)

    def test_formula_job_dashes_are_not_silently_promoted_to_no_worker(self):
        woodland = next(f for f in self.data["facilities"] if f["facility_id"] == "woodland")
        well = next(f for f in self.data["facilities"] if f["facility_id"] == "well")
        bouncy = next(f for f in self.data["facilities"] if f["facility_id"] == "bouncy-brew-keg")
        phono = next(f for f in self.data["facilities"] if f["facility_id"] == "phonolfactory-table")
        self.assertFalse(woodland["formula_ability_evidence"]["metabot_recipe_rows_show_water"])
        self.assertFalse(woodland["formula_ability_evidence"]["metabot_recipe_rows_show_earth"])
        self.assertEqual(well["formula_ability_evidence"]["metabot_recipe_rows_with_dash_job_field"], 10)
        self.assertEqual(bouncy["formula_ability_evidence"]["metabot_recipe_rows_with_dash_job_field"], 20)
        self.assertEqual(phono["formula_ability_evidence"]["metabot_recipe_rows_with_dash_job_field"], 16)

    def test_job_membership_reconciliation_is_not_a_recipe_deficit(self):
        jobs = self.data["recipe_row_job_reconciliation"]
        self.assertEqual(jobs["facility_recipe_rows"], 263)
        self.assertEqual(jobs["displayed_job_memberships"], 215)
        self.assertEqual(jobs["rows_with_dash_job_field"], 52)
        self.assertEqual(jobs["rows_with_one_or_more_job_fields"], 211)
        self.assertEqual(jobs["extra_memberships_from_multi_job_rows"], 4)
        self.assertEqual(jobs["rows_with_one_or_more_job_fields"] + jobs["rows_with_dash_job_field"], 263)
        self.assertEqual(jobs["rows_with_one_or_more_job_fields"] + jobs["extra_memberships_from_multi_job_rows"], 215)

    def test_aniimotools_station_census_and_recipe_counts_are_separate(self):
        scope = self.data["aniimotools_station_scope"]
        counts = self.data["recipe_count_context"]
        self.assertEqual(scope["staffed_stations"], 27)
        self.assertEqual(counts["aniimotools_facility_recipe_rows"], 254)
        self.assertEqual(sum(counts["aniimotools_by_facility"].values()), 254)
        self.assertIn("Storage Unit", self.data["scope_reconciliation"]["source_membership"]["aniimotools"]["omitted_from_27_station_list"])

    def test_aniimotools_confirms_work_types_omitted_by_metabot(self):
        farmland = next(f for f in self.data["facilities"] if f["facility_id"] == "farmland")
        woodland = next(f for f in self.data["facilities"] if f["facility_id"] == "woodland")
        well = next(f for f in self.data["facilities"] if f["facility_id"] == "well")
        phono = next(f for f in self.data["facilities"] if f["facility_id"] == "phonolfactory-table")
        self.assertEqual({x["work_type"] for x in farmland["aniimotools_work_type_levels"]}, {"Grass","Water","Earth","Dark"})
        self.assertEqual({x["work_type"] for x in woodland["aniimotools_work_type_levels"]}, {"Grass","Water","Earth","Dark"})
        self.assertEqual(well["aniimotools_work_type_levels"][0]["work_type"], "Water")
        self.assertEqual(phono["aniimotools_work_type_levels"][0]["work_type"], "Perfumery")
        self.assertEqual(woodland["byproducts"][0]["item"], "Wood Block")

    def test_mine_byproduct_and_work_rates_are_level_specific(self):
        mine = next(f for f in self.data["facilities"] if f["facility_id"] == "mine")
        self.assertEqual(mine["byproducts"][0]["quantities_by_level"], [3,16,32,56,86,122,165])
        self.assertEqual(mine["facility_level_details"]["recommended_earth_level_by_recipe"], [1,2,2,3,3,3,3])
        self.assertEqual(self.data["worker_rules"]["work_rate_by_required_ability_level"]["level_3"], [30,60,90,120])
        self.assertEqual(self.data["worker_rules"]["empty_food_bowl_multiplier"], 0.2)

    def test_phonolfactory_and_bouncy_work_rate_variance_is_preserved(self):
        phono = next(f for f in self.data["facilities"] if f["facility_id"] == "phonolfactory-table")
        bouncy = next(f for f in self.data["facilities"] if f["facility_id"] == "bouncy-brew-keg")
        self.assertEqual(phono["aniimotools_work_rate_table"]["required_level_2"], [45,60,180,240])
        self.assertEqual(bouncy["aniimotools_work_rate_table"]["required_level_3"], [30,45,60,180])
        self.assertEqual(self.data["worker_rules"]["work_rate_source_conflicts"][0]["status"], "CONFLICTING EVIDENCE")

    def test_staffed_auxiliary_facilities_have_distinct_work_and_range(self):
        heat = next(f for f in self.data["facilities"] if f["facility_id"] == "heat-furnace")
        cooling = next(f for f in self.data["facilities"] if f["facility_id"] == "cooling-unit")
        sunlamp = next(f for f in self.data["facilities"] if f["facility_id"] == "sunlamp")
        generator = next(f for f in self.data["facilities"] if f["facility_id"] == "crackle-power-network")
        self.assertEqual(heat["aniimotools_level_details"]["coverage"], "9×9")
        self.assertEqual(cooling["aniimotools_level_details"]["work_type"], "Ice Lv.1–2 required")
        self.assertEqual(sunlamp["aniimotools_level_details"]["available_work_forms"], 11)
        self.assertEqual(generator["aniimotools_level_details"]["output_watts"], [600,800,1000,1200,1500])
        self.assertTrue(heat["aniimotools_level_details"]["active_only_while_worker_assigned"])

    def test_sunlamp_placement_limit_conflict_is_preserved(self):
        sunlamp = next(f for f in self.data["facilities"] if f["facility_id"] == "sunlamp")
        self.assertEqual(sunlamp["placement_limit_by_source"]["aniimoverse_2026_11_14"], "One per Homeland")
        self.assertIn("3 at RV19", sunlamp["placement_limit_by_source"]["aniimotools_checked_2026_11_27"])
        self.assertEqual(sunlamp["source_status"], "CONFLICTING EVIDENCE")


if __name__ == "__main__":
    unittest.main()


class HomelandEventRecipeAvailabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(
            (ROOT / "data/homeland-event-recipe-availability.json").read_text(encoding="utf-8")
        )
        cls.events = {event["event_id"]: event for event in cls.data["events"]}

    def test_event_recipe_rows_are_kept_separate_from_permanent_recipes(self):
        harvest = self.events["harvest-moon-festival-2026"]
        magical = self.events["magical-wonder-night-2026"]
        spud = self.events["starflash-spud-buddies-assemble-2026"]
        self.assertEqual(len(harvest["recipes"]), 8)
        self.assertEqual(len(magical["recipes"]), 11)
        self.assertEqual(spud["recipe"]["output"], "Captain Spud")
        self.assertEqual(
            len(harvest["recipes"]) + len(magical["recipes"]) + 1,
            20,
        )

    def test_harvest_moon_is_archived_and_not_producible(self):
        harvest = self.events["harvest-moon-festival-2026"]
        self.assertEqual(harvest["event_state"], "ENDED")
        self.assertEqual(harvest["production_status"], "NOT_PRODUCIBLE_AFTER_EVENT")
        self.assertEqual(
            {row["availability_state"] for row in harvest["recipes"]},
            {"ARCHIVED_DISABLED"},
        )
        self.assertEqual(harvest["recipe_note_economy"]["paid_total_moonray_wheat"], 360)

    def test_magical_wonder_night_has_seven_shop_notes_and_two_unresolved_unlocks(self):
        magical = self.events["magical-wonder-night-2026"]
        notes = magical["formula_note_shop"]
        self.assertEqual(notes["notes"], 7)
        self.assertEqual(notes["total_cost"], 600)
        self.assertEqual(
            set(notes["not_listed"]),
            {"Sea Salt Roasted Pumpkin", "Candied Lanternfruit"},
        )
        self.assertEqual(
            sum(1 for row in magical["recipes"] if row.get("availability_state") == "ACTIVE_LIMITED_WINDOW"),
            11,
        )

    def test_magical_crop_tier_and_growth_time_conflict_are_preserved(self):
        magical = self.events["magical-wonder-night-2026"]
        crops = [row for row in magical["recipes"] if row.get("recipe_kind") == "seasonal_crop_formula"]
        self.assertEqual({row["facility_tier"] for row in crops}, {"T5"})
        for row in crops:
            self.assertEqual(row["growth_time_status"], "CONDITIONAL_VARIANCE_NEEDS_CLIENT_TEST")
            self.assertEqual(
                {item["time"] for item in row["growth_time_reports"]},
                {"40 minutes real time", "40 minutes", "30 minutes", "30 minutes base"},
            )

    def test_all_five_seasonal_farmland_outputs_are_accounted_for(self):
        harvest = self.events["harvest-moon-festival-2026"]
        magical = self.events["magical-wonder-night-2026"]
        seasonal_crops = [
            row["output"] for row in harvest["recipes"] + magical["recipes"]
            if row.get("recipe_kind") in {"seasonal_crop", "seasonal_crop_formula"}
        ]
        seasonal_crops.append(self.events["starflash-spud-buddies-assemble-2026"]["recipe"]["output"])
        self.assertEqual(
            set(seasonal_crops),
            {"Moondew Radish", "Waxing Moon Pepper", "Magic Pumpkin", "Memory Lanternfruit", "Captain Spud"},
        )

    def test_event_statuses_use_the_repository_validation_vocabulary(self):
        from scripts.validate_data import validate_status_values
        self.assertEqual(validate_status_values(self.data), [])


    def test_event_catalogue_counts_preserve_source_scope_and_electric_methods(self):
        coverage = self.data["source_coverage"]
        self.assertEqual(coverage["aniimotools_current_recipe_index"]["total_rows"], 468)
        self.assertEqual(coverage["aniimotools_current_recipe_index"]["unique_event_recipe_identities"], 19)
        self.assertEqual(coverage["aniimotools_current_recipe_index"]["event_production_method_rows"], 34)
        self.assertFalse(coverage["captain_spud"]["included_in_aniimotools_468_index"])
        self.assertEqual(coverage["total_unique_event_recipe_identities_across_reviewed_sources"], 20)
        self.assertEqual(coverage["total_method_rows_if_standard_and_electric_are_separate"], 35)

    def test_harvest_moon_future_return_is_not_misrepresented_as_scheduled(self):
        rerun = self.events["harvest-moon-festival-2026"]["rerun_note"]
        self.assertIsNone(rerun["exact_return_date"])
        self.assertIn("future season events", rerun["official_notice"])
        self.assertIn("do not assume", rerun["recipe_note_reavailability"])


    def test_magical_wonder_night_quest_step_three_unlocks_four_formula_notes(self):
        magical = self.events["magical-wonder-night-2026"]
        quest = magical["formula_note_shop"]["quest_reward"]
        self.assertEqual(quest["quest"], "The Pumpkin God's Journey")
        self.assertEqual(quest["step"], 3)
        self.assertEqual(len(quest["notes"]), 4)
        self.assertEqual(quest["additional_reward"], "100 Weird Jelly Beans")
        unlocks = {item["unlocks"] for item in quest["notes"]}
        self.assertEqual(
            unlocks,
            {"Magic Pumpkin", "Memory Lanternfruit", "Sea Salt Roasted Pumpkin", "Candied Lanternfruit"},
        )


    def test_magical_processing_recipe_levels_keep_pre_patch_and_current_values_separate(self):
        magical = self.events["magical-wonder-night-2026"]
        rows = {row["output"]: row for row in magical["recipes"]}
        expected_pre_patch = {
            "Sea Salt Roasted Pumpkin": 4,
            "Candied Lanternfruit": 2,
            "Magic Pumpkin Lantern": 4,
            "Memory Lantern": 4,
            "Magic Pumpkin Cake": 2,
            "Gleam Fruit Nectar": 2,
            "Honey-Glazed Pumpkin Cup": 2,
            "Golden Lantern Pumpkin Soup": 3,
            "Glowfruit Lantern Set": 5,
        }
        for output, old_level in expected_pre_patch.items():
            with self.subTest(output=output):
                self.assertEqual(rows[output]["pre_november_05_facility_level"], old_level)
                self.assertEqual(rows[output]["current_facility_tier"], "T1 (AniimoTools current recipe index)")
        crops = [row for row in magical["recipes"] if row.get("recipe_kind") == "seasonal_crop_formula"]
        self.assertEqual({row["facility_tier"] for row in crops}, {"T5"})


    def test_magical_wonder_night_cutoff_time_conflict_is_preserved(self):
        magical = self.events["magical-wonder-night-2026"]
        self.assertEqual(magical["end_time_status"], "CONFLICTING_SOURCE_MODELS")
        self.assertEqual(magical["official_end_server_local"], "2026-12-10T03:59:00")
        reports = magical["alternate_end_reports"]
        self.assertTrue(any("09:00 KST" in item["reported"] for item in reports))
        self.assertTrue(any("23:59 UTC" in item["reported"] for item in reports))


    def test_spud_buddies_event_slots_are_not_assigned_to_regions_without_evidence(self):
        spud = self.events["starflash-spud-buddies-assemble-2026"]
        self.assertEqual(spud["region_mapping_status"], "UNCONFIRMED")
        self.assertEqual(len(spud["planned_end_slots_utc"]), 4)
        self.assertIn("not a live schedule", spud["schedule_caveat"])


    def test_magical_crop_growth_model_separates_base_from_environment_penalty(self):
        magical = self.events["magical-wonder-night-2026"]
        crop = next(row for row in magical["recipes"] if row["output"] == "Magic Pumpkin")
        model = crop["growth_time_model"]
        self.assertIn("30 minutes", model["base_time_report"])
        self.assertIn("40 minutes", model["observed_or_guide_time"])
        self.assertIn("off-environment plot grows more slowly", model["possible_modifier"])
        self.assertTrue(any("Light" in item for item in crop["environment_requirements"]))
