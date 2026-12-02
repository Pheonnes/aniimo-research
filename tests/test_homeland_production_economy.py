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

    def test_dataset_remains_in_progress(self):
        self.assertEqual(self.data["status"], "IN PROGRESS")
        self.assertGreaterEqual(len(self.data["open_questions"]), 5)


if __name__ == "__main__":
    unittest.main()
