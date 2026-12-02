import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class HomelandProductionEconomyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/homeland-production-economy.json").read_text(encoding="utf-8"))

    def test_raw_production_source_row_counts(self):
        raw = self.data["raw_production"]
        self.assertEqual(len(raw["farmland"]), 25)
        self.assertEqual(len(raw["woodland"]), 17)
        self.assertEqual(len(raw["mine"]), 7)
        self.assertEqual(len(raw["well"]), 10)

    def test_work_rate_categories_are_separate(self):
        matrices = self.data["production_timing_model"]["ability_work_rate_matrices"]
        self.assertEqual(matrices["processing"]["rows"][0]["worker_level_4"], 300)
        self.assertEqual(matrices["field_mine_well_play"]["rows"][0]["worker_level_4"], 150)

    def test_empty_food_bowl_is_not_a_recipe_yield_modifier(self):
        modifiers = self.data["production_timing_model"]["modifiers"]
        hunger = next(x for x in modifiers if x["modifier"] == "empty_food_bowl")
        self.assertEqual(hunger["effect"], "0.2x work rate")

    def test_recipe_note_and_formula_note_are_distinct(self):
        types = {x["type"] for x in self.data["recipe_unlock_categories"]}
        self.assertIn("recipe_note", types)
        self.assertIn("formula_note", types)

    def test_dream_spark_note_costs_are_explicit_not_inferred(self):
        notes = self.data["dream_spark_recipe_note_unlocks"]
        recipe_notes = [x for x in notes if x["note_type"] == "Recipe Note"]
        self.assertEqual(len(recipe_notes), 6)
        self.assertTrue(all(x["exchange_cost_dream_sparks"] == 1 for x in recipe_notes))
        seasonal = next(x for x in notes if x["note_name"] == "Formula Notes - Magic Pumpkin")
        self.assertIsNone(seasonal["exchange_cost_dream_sparks"])

    def test_byproducts_are_separate_outputs(self):
        mine = self.data["raw_production"]["mine"][0]
        woodland = self.data["raw_production"]["woodland"][0]
        self.assertEqual(mine["outputs"][1]["item"], "Mineral Sand")
        self.assertEqual(mine["outputs"][1]["role"], "byproduct")
        self.assertEqual(woodland["outputs"][1]["item"], "Wood Block")
        self.assertEqual(woodland["outputs"][1]["role"], "byproduct")

    def test_source_count_is_method_rows_not_unique_recipe_claim(self):
        source = self.data["scope"]["recipe_catalogue_source_count"]
        self.assertEqual(source["method_rows"], 468)
        self.assertTrue(source["includes_electric_mode_variants"])
        self.assertIsNone(source["unique_recipe_count"])

    def test_seed_costs_are_separate_from_sale_value(self):
        wheat = next(x for x in self.data["raw_production"]["farmland"] if x["item"] == "Wheat" and x["method"] == "standard")
        potato = next(x for x in self.data["raw_production"]["farmland"] if x["item"] == "Potato" and x["method"] == "standard")
        self.assertEqual(wheat["inputs"][0]["unit_cost_home_coins"], 0)
        self.assertEqual(potato["inputs"][0]["unit_cost_home_coins"], 1)
        self.assertIsNotNone(wheat["net_home_coins_per_growth_hour_after_seed_cost"])

    def test_seasonal_crops_not_sold_at_coop(self):
        for name in ["Magic Pumpkin", "Memory Lanternfruit"]:
            row = next(x for x in self.data["raw_production"]["farmland"] if x["item"] == name)
            self.assertIsNone(row["outputs"][0]["sell_value_batch_home_coins"])
            self.assertEqual(row["outputs"][0]["sell_price_status"], "CONFLICTING")
            self.assertEqual(len(row["outputs"][0]["reported_sale_values"]), 3)
        for name in ["Moondew Radish", "Waxing Moon Pepper"]:
            row = next(x for x in self.data["raw_production"]["farmland"] if x["item"] == name)
            self.assertIsNone(row["outputs"][0]["sell_value_batch_home_coins"])
            self.assertEqual(row["outputs"][0]["sell_price_status"], "NOT SOLD AT CO-OP STORE (SINGLE SOURCE)")

    def test_facility_stock_capacity_is_not_yield(self):
        stock = self.data["facility_stock_capacity_by_level"]["levels"]
        self.assertEqual(stock["Farmland"], [5, 10, 15, 20, 25, 30, 35, 40])
        self.assertEqual(stock["Mine"], [120, 200, 200, 200, 200, 200, 200])

    def test_player_assistance_is_separate_and_additive(self):
        assistance = self.data["production_timing_model"]["player_assistance"]
        self.assertEqual(assistance["rate_work_units_per_minute"], 120)
        rock = self.data["raw_production"]["mine"][0]
        self.assertEqual(rock["worker_plus_player_minutes_at_recommended_level"], 5)
        self.assertEqual(rock["player_alone_minutes"], 7.5)

    def test_processing_examples_calculate_net_value_added(self):
        soup = next(x for x in self.data["processed_sale_examples"] if x["recipe_id"] == "potato-soup")
        self.assertEqual(soup["raw_input_opportunity_cost_home_coins"], 488)
        self.assertEqual(soup["outputs"][0]["sell_value_batch_home_coins"], 750)
        self.assertEqual(soup["derived_net_value_added_home_coins"], 262)
        self.assertTrue(soup["player_assistance_applicable"])

    def test_seasonal_processed_chains_have_value_added_only_when_inputs_are_priced(self):
        examples = {x["recipe_id"]: x for x in self.data["processed_sale_examples"]}
        lantern_set = examples["glowfruit-lantern-set"]
        pumpkin_cup = examples["honey-glazed-pumpkin-cup"]
        pumpkin_lantern = examples["magic-pumpkin-lantern"]
        self.assertEqual(lantern_set["derived_net_value_added_home_coins"], 840)
        self.assertEqual(pumpkin_cup["derived_net_value_added_home_coins"], 990)
        self.assertIsNone(pumpkin_lantern["derived_net_value_added_home_coins"])
        self.assertEqual(pumpkin_lantern["confidence"], "CONFLICTING INPUT PRICE; OUTPUT/RECIPE VERIFIED")

    def test_family_only_resource_methods_are_complete_and_separate(self):
        rows = self.data["family_resource_production"]
        self.assertEqual(len(rows), 14)
        self.assertTrue(all(x["family_only"] for x in rows))
        self.assertTrue(all(x["work_ability"] == "Leisure" for x in rows))
        self.assertTrue(all(x["exact_form_eligibility"].startswith("Species family is source-listed") for x in rows))

    def test_processing_rows_keep_facility_rv_gate_separate(self):
        examples = {x["recipe_id"]: x for x in self.data["processed_sale_examples"]}
        self.assertEqual(examples["woolen-yarn"]["minimum_rv"], 10)
        self.assertEqual(examples["pearl-powder"]["minimum_rv"], 18)
        self.assertEqual(examples["cocoa-sweet-cone"]["minimum_rv"], 22)
        self.assertEqual(examples["star-diamond"]["minimum_rv"], 20)

    def test_recipe_note_examples_have_separate_dream_spark_gates(self):
        examples = {x["recipe_id"]: x for x in self.data["processed_sale_examples"]}
        self.assertEqual(examples["rose-shortbread"]["unlock_gates"][0]["dream_spark_cost"], 1)
        self.assertEqual(examples["ginseng-porridge"]["unlock_gates"][0]["dream_spark_cost"], 1)
        self.assertEqual(examples["strawberry-candy"]["facility"], "Blazing Stove")
        self.assertEqual(examples["strawberry-candy"]["minimum_rv"], 16)

    def test_e_mode_power_rules_and_generator_levels(self):
        power = self.data["power_system"]
        self.assertEqual(len(power["e_mode_eligible_facilities"]), 16)
        self.assertEqual([x["power_output_w"] for x in power["generator"]["levels"]], [600, 800, 1000, 1200, 1500])
        self.assertEqual(power["draw_rules"]["processing_facilities"]["watts_per_facility_level"], 15)
        self.assertEqual(power["draw_rules"]["heavy_facilities"]["watts_per_facility_level"], 30)
        self.assertEqual(power["grid"]["maximum_draw_for_120_percent"]["generator_600w"], 500)

    def test_climate_support_units_are_non_production_and_range_limited(self):
        units = self.data["environment_support"]["units"]
        self.assertEqual(set(units), {"Heat Furnace", "Cooling Unit", "Sunlamp"})
        self.assertTrue(all(not x["produces_items"] if "produces_items" in x else not x["production_outputs"] for x in units.values()))
        self.assertTrue(all(x["coverage"] == "9×9" and x["e_mode"] is False for x in units.values()))
        self.assertEqual(units["Sunlamp"]["placement_limits"][-1], {"rv": 19, "max_units": 3})

    def test_dataset_remains_in_progress(self):
        self.assertEqual(self.data["status"], "IN PROGRESS")
        self.assertGreaterEqual(len(self.data["open_questions"]), 5)


if __name__ == "__main__":
    unittest.main()
