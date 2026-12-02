import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "homeland-recipe-unlock-progression.json"


class TestHomelandRecipeUnlockProgression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA.read_text(encoding="utf-8"))

    def test_module_gates_are_separate_and_complete(self):
        gates = self.data["module_gates"]
        self.assertEqual(len(gates), 33)
        counts = {}
        for gate in gates:
            counts[gate["module"]] = counts.get(gate["module"], 0) + 1
            self.assertIn("tier", gate)
            self.assertIn("rv", gate)
            self.assertIn("facility", gate)
            self.assertEqual(gate["unlock_type"], "rv_module_tier")
        self.assertEqual(counts, {
            "Ecological Module": 9,
            "Resource Detector": 10,
            "Kitchen Module": 6,
            "Crafting Module": 8,
        })

    def test_facility_level_and_module_gate_are_independent(self):
        examples = {x["output"]: x for x in self.data["recipe_unlock_examples"]}
        quick_wheat = examples["Quick Wheat"]
        self.assertEqual(quick_wheat["required_facility_level"], 2)
        self.assertEqual(quick_wheat["minimum_rv"], 3)
        self.assertEqual(quick_wheat["additional_gate"], "Ecological Module tier 1")
        premium_mix = examples["Premium Mixed Perfume"]
        self.assertEqual(premium_mix["minimum_rv"], 22)
        self.assertEqual(premium_mix["additional_gate"], "Crafting Module tier 7")

    def test_six_dream_spark_recipe_notes_are_one_time_one_spark_unlocks(self):
        notes = self.data["dream_spark_recipe_notes"]
        self.assertEqual(len(notes), 6)
        self.assertTrue(all(x["cost"] == 1 and x["exchange_limit"] == 1 for x in notes))
        recipes = {x["recipe"] for x in notes}
        self.assertEqual(recipes, {
            "Rose Shortbread", "Potato Kvass", "Ginseng Porridge",
            "Strawberry Candy", "Flowers in a Bottle", "Lotion"
        })

    def test_formula_notes_keep_dream_spark_and_event_routes_separate(self):
        notes = {x["recipe"]: x for x in self.data["dream_spark_formula_notes"]}
        self.assertEqual(notes["Orange Flower Rice Drink"]["cost"], 1)
        self.assertEqual(notes["Magic Pumpkin"]["source"], "Home Season quest reward")
        self.assertEqual(notes["Magic Pumpkin"]["cost"], None)
        self.assertEqual(notes["Memory Lanternfruit"]["note"], "Formula Notes - Remembrance Lampfruit")
        self.assertEqual(notes["Memory Lanternfruit"]["source"], "Home Season quest reward")

    def test_mutation_and_power_modules_are_not_recipe_yield_modules(self):
        effects = {x["module"]: x for x in self.data["module_non_recipe_effects"]}
        self.assertIn("mutation", effects["Plant Research Module"]["classification"])
        self.assertIn("not a base recipe-yield multiplier", effects["Plant Research Module"]["classification"])
        self.assertIn("E-mode", effects["Power Module"]["effect"])
        self.assertNotIn("Plant Research Module", {x["module"] for x in self.data["module_gates"]})
        self.assertNotIn("Power Module", {x["module"] for x in self.data["module_gates"]})


if __name__ == "__main__":
    unittest.main()
