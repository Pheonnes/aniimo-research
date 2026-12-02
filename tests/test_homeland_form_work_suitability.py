import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class HomelandExactFormWorkSuitabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/homeland-form-work-suitability.json").read_text(encoding="utf-8"))
        cls.details = json.loads((ROOT / "data/aniimo-detail-records.json").read_text(encoding="utf-8"))
        cls.profiles = {row["form_id"]: row for row in cls.data["form_profiles"]}

    def test_coraliz_rainfall_does_not_inherit_basic_abilities(self):
        basic = self.profiles["coraliz-basic"]["homeland_abilities"]
        rainfall = self.profiles["coraliz-rainfall"]["homeland_abilities"]
        self.assertIn({"ability": "Water", "level": 2}, basic)
        self.assertNotIn("Water", [row["ability"] for row in rainfall])
        self.assertEqual(rainfall, [{"ability": "Earth", "level": 1}, {"ability": "Hauling", "level": 1}])

    def test_regional_forms_can_add_work_abilities(self):
        basic = self.profiles["emberpup-basic"]["homeland_abilities"]
        highland = self.profiles["emberpup-highland"]["homeland_abilities"]
        self.assertIn({"ability": "Earth", "level": 1}, highland)
        self.assertNotIn({"ability": "Earth", "level": 1}, basic)

    def test_prismana_form_can_change_multiple_abilities(self):
        profile = self.profiles["luminelle-prismana"]["homeland_abilities"]
        self.assertIn({"ability": "Light", "level": 3}, profile)
        self.assertIn({"ability": "Lightning", "level": 4}, profile)
        self.assertIn({"ability": "Artisanship", "level": 4}, profile)

    def test_rv1_is_not_a_staffed_production_stage(self):
        gate = next(row for row in self.data["model"]["progression"] if row["gate"] == "RV1")
        self.assertEqual(gate["earliest_work_rv"], 2)
        self.assertIn("cannot yet be assigned", gate["rule"])

    def test_personality_bonus_is_mapped_to_facility_not_ability(self):
        bonuses = self.data["model"]["personality_bonus"]
        self.assertEqual(bonuses["E"], ["Bouncy Brew Keg", "Woodworking Bench"])
        self.assertIn("Farmland", self.data["model"]["no_personality_bonus"])
        self.assertEqual(sum(len(v) for v in bonuses.values()), 19)

    def test_starter_and_legendary_categories_are_separate(self):
        lunara = self.profiles["lunara-special-starter"]
        irisalis = self.profiles["irisalis-legendary"]
        self.assertEqual(lunara["form_type"], "Special")
        self.assertEqual(irisalis["form_type"], "Legendary")
        self.assertIn("Student I", irisalis["acquisition_note"])

    def test_existing_detail_records_keep_work_abilities_per_form(self):
        for record in self.details["records"]:
            if record["name"] not in {"Coraliz", "Emberpup"}:
                continue
            self.assertNotIn("homeland_abilities", record)
            for form in record["forms"]:
                self.assertIn("homeland_abilities", form)
