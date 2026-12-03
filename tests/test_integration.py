
import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class TestIntegration(unittest.TestCase):

    def test_production_workflow(self):
        root = Path(__file__).resolve().parents[1]

        with tempfile.TemporaryDirectory() as folder:
            work = Path(folder)
            (work / "data").mkdir()
            (work / "reports").mkdir()

            dataset = [
                "sample_id,study_id,collection_date,assay_value,review_status",
                "A01,TEST,2026-11-01,0,Approved",
                "A02,TEST,2026-11-02,100,Pending",
                "A02,TEST,2026-11-03,-1,Approved",
                "A03,TEST,2026-11-04,nan,Approved",
                "A04,TEST,invalid-date,50,",
                "A05,TEST,2026-11-05,inf,Approved",
            ]

            (work / "data/research_samples.csv").write_text(
                "\n".join(dataset) + "\n"
            )

            for script in [
                "validate_samples.py",
                "generate_exceptions.py",
            ]:
                subprocess.run(
                    [sys.executable, str(root / "scripts" / script)],
                    cwd=work,
                    check=True,
                    capture_output=True,
                    text=True,
                )

            with open(work / "reports/validation_exceptions.csv") as file:
                findings = list(csv.DictReader(file))

            self.assertEqual(len(findings), 6)

            invalid_assays = {
                row["sample_id"]
                for row in findings
                if row["validation_category"] == "Invalid Assay"
            }

            self.assertEqual(invalid_assays, {"A02", "A03", "A05"})


if __name__ == "__main__":
    unittest.main()
