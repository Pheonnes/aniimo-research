import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class HomelandPlotProgressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(
            (ROOT / "data/homeland-plot-progression.json").read_text(encoding="utf-8")
        )
        cls.levels = cls.data["rv_levels"]

    def test_complete_rv1_to_rv22_sequence(self):
        self.assertEqual(len(self.levels), 22)
        self.assertEqual([row["rv_level"] for row in self.levels], list(range(1, 23)))

    def test_farmland_pattern_and_plateau(self):
        counts = [row["farmland_max_placements"] for row in self.levels]
        self.assertEqual(counts[0], 4)
        self.assertEqual(counts[1:19], list(range(6, 41, 2)))
        self.assertEqual(counts[19:21], [40, 40])
        self.assertEqual(counts[21], 42)

    def test_woodland_pattern_and_plateau(self):
        counts = [row["woodland_max_placements"] for row in self.levels]
        self.assertIsNone(counts[0])
        self.assertEqual(counts[1], 3)
        self.assertEqual(counts[2:19], list(range(4, 21)))
        self.assertEqual(counts[19:21], [20, 20])
        self.assertEqual(counts[21], 21)

    def test_combined_growable_capacity(self):
        self.assertEqual(self.levels[0]["total_growable_plots"], 4)
        self.assertEqual(self.levels[18]["total_growable_plots"], 60)
        self.assertEqual(self.levels[19]["total_growable_plots"], 60)
        self.assertEqual(self.levels[20]["total_growable_plots"], 60)
        self.assertEqual(self.levels[21]["total_growable_plots"], 63)

    def test_facility_level_unlocks_are_separate_from_plot_counts(self):
        self.assertEqual(self.data["facility_level_unlocks"]["farmland"], {
            "1": 1, "2": 2, "3": 5, "4": 7, "5": 9, "6": 12, "7": 16, "8": 21
        })
        self.assertEqual(self.data["facility_level_unlocks"]["woodland"], {
            "1": 2, "2": 4, "3": 7, "4": 11, "5": 14, "6": 18
        })

    def test_rv22_gate_is_not_post_upgrade_capacity(self):
        gate = next(row for row in self.data["upgrade_gate_requirements_sample"] if row["target_rv"] == 22)
        self.assertEqual(gate["farmland_plots"], 40)
        self.assertEqual(gate["farmland_required_facility_level"], 8)
        self.assertEqual(gate["other_plot_requirements"], [{"facility": "Well", "count": 4}])
        self.assertEqual(self.levels[21]["farmland_max_placements"], 42)
        self.assertEqual(self.levels[21]["woodland_max_placements"], 21)

    def test_woodland_rv1_source_conflict_is_preserved(self):
        conflict = self.data["source_conflicts"][0]
        self.assertIn("RV 1: 3", conflict["issue"])
        self.assertIn("RV2=3", conflict["resolution"])

    def test_plot_capacity_is_not_worker_capacity(self):
        self.assertTrue(self.data["production_constraints"])
        self.assertIn("not worker count", self.data["production_constraints"][0]["finding"].lower())

    def test_dataset_retains_scope_and_source_limits(self):
        self.assertEqual(self.data["status"], "PARTIALLY VERIFIED")
        self.assertGreaterEqual(len(self.data["sources"]), 3)
        self.assertIn("not", self.data["scope"]["definition"].lower())


if __name__ == "__main__":
    unittest.main()
