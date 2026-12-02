import unittest

from scripts.validate_data import normalize_section, validate_json_files


class SkillSectionRegressionTests(unittest.TestCase):
    def test_all_current_and_legacy_sections_are_classified(self):
        cases = {
            "Combat": "combat",
            "Combat Skills": "combat",
            "Offensive Skills": "combat",
            "Innate": "innate",
            "Innate Skills": "innate",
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


if __name__ == "__main__":
    unittest.main()
