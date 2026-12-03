import csv
import unittest

class TestResearchValidation(unittest.TestCase):

    def test_dataset_record_count(self):
        with open("data/research_samples.csv", newline="") as file:
            records = list(csv.DictReader(file))

        self.assertEqual(len(records), 12)

    def test_exception_report_count(self):
        with open("reports/validation_exceptions.csv", newline="") as file:
            findings = list(csv.DictReader(file))

        self.assertEqual(len(findings), 6)

    def test_expected_sample_ids(self):
        with open("reports/validation_exceptions.csv", newline="") as file:
            findings = list(csv.DictReader(file))

        actual_ids = {row["sample_id"] for row in findings}

        expected_ids = {
            "S003", "S008", "S009",
            "S010", "S011", "S012"
        }

        self.assertEqual(actual_ids, expected_ids)

if __name__ == "__main__":
    unittest.main()
