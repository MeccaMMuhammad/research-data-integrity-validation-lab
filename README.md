
# Research Data Integrity & Validation Lab

## Project Overview
An Ubuntu-based Python project demonstrating
automated data-quality checks for synthetic
pharmaceutical and biotechnology research records.

## Technologies
- Ubuntu Linux / WSL 2
- Python 3
- Bash
- CSV
- Git
- Python unittest
- SHA-256

## Validation Features
- Duplicate sample ID detection
- Missing data detection
- Collection date validation
- Assay value range validation
- Automated summary report
- CSV exception reporting
- File integrity verification

## Dataset
12 synthetic laboratory records.

Verified results:
- 12 synthetic laboratory records reviewed
- 6 validation findings identified
- 11 automated tests passed
  - 3 output verification tests
  - 7 standalone boundary-helper tests (not direct production-function tests)
  - 1 production workflow integration test (executes both scripts)

These tests cover specific observed behaviors; they are not exhaustive verification or formal GxP validation. See the [test coverage reference](docs/reference/validation-rules.md#test-coverage) and [QA/UAT evidence](docs/validation_test_evidence.md).

## How to Run
1. Open Ubuntu.
2. Navigate to the project directory.
3. Run the validation script.
4. Generate the exception report.
5. Execute the automated tests.

## Commands


Run the validation script:

```bash
python3 scripts/validate_samples.py
```

Generate the exception report:

```bash
python3 scripts/generate_exceptions.py
```

Execute all automated tests:

```bash
python3 -m unittest discover -s tests -v
```


## Documentation

Start with the [documentation home](docs/index.md), organized using the Diátaxis framework:

- [Tutorial: Run your first validation](docs/tutorials/first-validation.md)
- [How-to: Generate reports](docs/how-to/generate-reports.md)
- [How-to: Verify input integrity](docs/how-to/verify-input.md)
- [Reference: Validation rules and outputs](docs/reference/validation-rules.md)
- [Explanation: Data quality and reproducibility](docs/explanation/data-integrity.md)

Additional project evidence:

- [Validation Work Instruction](docs/validation_work_instruction.md)
- [QA/UAT Test Evidence](docs/validation_test_evidence.md)

## Reports
- reports/validation_summary.txt
- reports/validation_exceptions.csv
- reports/test_results.txt
- reports/input_sha256.txt

## Professional Relevance
Demonstrates research data-quality review,
exception reporting, automated testing,
technical documentation, and Linux workflows.

## Limitations
Uses entirely synthetic data.
This is an educational portfolio project,
not a formally validated GxP system.
