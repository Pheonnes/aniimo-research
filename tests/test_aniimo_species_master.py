import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MASTER = json.loads((ROOT / "data/aniimo-species-master.json").read_text(encoding="utf-8"))
FORMS = json.loads((ROOT / "data/aniimo-form-index.json").read_text(encoding="utf-8"))
DETAILS = json.loads((ROOT / "data/aniimo-detail-records.json").read_text(encoding="utf-8"))


class AniimoSpeciesMasterTests(unittest.TestCase):
    def test_roster_scope_counts(self):
        records = MASTER["records"]
        self.assertEqual(len(records), 124)
        scopes = {}
        for record in records:
            scope = record["source_identity"]["source_scope"]
            scopes[scope] = scopes.get(scope, 0) + 1
        self.assertEqual(scopes["numbered_main_roster"], 86)
        self.assertEqual(scopes["whisperwake_roster"], 29)
        self.assertEqual(scopes["special_or_additional_roster"], 9)

    def test_record_ids_are_unique_across_local_numbering(self):
        ids = [record["record_id"] for record in MASTER["records"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(any(x.startswith("idyll-") for x in ids))
        self.assertTrue(any(x.startswith("whisperwake-") for x in ids))

    def test_detailed_coverage_is_not_inflated(self):
        self.assertEqual(MASTER["coverage"]["rows_with_full_detail_records"], 2)
        self.assertEqual(set(MASTER["coverage"]["detailed_records"]), {"Coraliz", "Emberpup"})

    def test_level_projection_is_not_base_stats(self):
        coraliz = next(x for x in DETAILS["records"] if x["name"] == "Coraliz")
        self.assertIsNone(coraliz["stats"]["base_stats"])
        self.assertTrue(coraliz["stats"]["observed_snapshots"])
        emberpup = next(x for x in DETAILS["records"] if x["name"] == "Emberpup")
        self.assertEqual(emberpup["stats"]["base_stats"]["hp"], 67)

    def test_conflicting_form_names_are_preserved(self):
        emberpup = next(x for x in MASTER["records"] if x["name"] == "Emberpup")
        names = {x["form_name"] for x in emberpup["forms"]}
        self.assertIn("Timberline Form", names)
        self.assertIn("Mountain Woods Form", names)
        self.assertEqual(emberpup["evidence"]["forms"]["status"], "CONFLICTING EVIDENCE")

    def test_form_count_units_remain_source_specific(self):
        sources = FORMS["morphology_snapshots"]
        self.assertEqual(sources[0]["reported_total_forms"], 277)
        self.assertEqual(sources[0]["reported_form_variants"], 141)
        self.assertEqual(sources[1]["reported_total"], 265)


if __name__ == "__main__":
    unittest.main()
