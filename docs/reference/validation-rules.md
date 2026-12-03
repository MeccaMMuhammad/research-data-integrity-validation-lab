# Dataset, validation rules, and outputs

This reference describes the behavior of the Python programs in `scripts/` as published in this repository. It is not a procedure for using them.

## Execution environment

| Item | Current behavior |
| --- | --- |
| Language | Python 3, using standard-library modules |
| Entry points | `scripts/validate_samples.py` and `scripts/generate_exceptions.py` |
| Input location | `data/research_samples.csv` relative to the working directory |
| Summary output | `reports/validation_summary.txt` |
| Exception output | `reports/validation_exceptions.csv` |
| Report overwrite | Both scripts open their respective report files in write mode |
| Test command | `python3 -m unittest discover -s tests -v` |
| Source integrity | `sha256sum -c reports/input_sha256.txt` on a system with `sha256sum` |

The scripts require the input file and output directory to exist. They do not accept command-line path options.

## Input CSV schema

| Field | Intended content | Current handling |
| --- | --- | --- |
| `sample_id` | Fictional sample identifier | Compared with previously seen values for duplicate detection |
| `study_id` | Fictional study identifier | Included in the missing-value check |
| `collection_date` | Calendar date formatted as `YYYY-MM-DD` | Parsed using `datetime.strptime(..., "%Y-%m-%d")` |
| `assay_value` | Fictional numeric measurement | Converted with `float()`, then checked for finiteness and range |
| `review_status` | Fictional record review status | Checked for missing values; no controlled-vocabulary validation |

The CSV header must contain the expected field names. The scripts use `csv.DictReader` and direct key access; missing headers or malformed rows can cause errors rather than a clean validation finding.

## Validation rules

| Category | Condition | Handling |
| --- | --- | --- |
| Duplicate ID | A `sample_id` appears after its first occurrence | Flags each subsequent occurrence; the first occurrence is not flagged |
| Missing Data | A field is empty or contains only whitespace | Adds a finding for each empty field |
| Invalid Date | Nonempty `collection_date` cannot be parsed with the configured date pattern | Flags an invalid date |
| Invalid Assay | Nonempty assay text is nonnumeric, non-finite, or outside the inclusive range 0–100 | Flags an invalid assay value |

A blank date or assay field is flagged as **Missing Data** and skipped by its separate date or assay-specific check. The 0–100 range is a **fictional validation constraint**, not a scientific reference range.

The date check uses Python's parser; it should not be interpreted as a strict byte-for-byte format validator beyond that implementation.

## Exception report schema

| Output column | Meaning |
| --- | --- |
| `sample_id` | Identifier of the affected record |
| `validation_category` | `Duplicate ID`, `Missing Data`, `Invalid Date`, or `Invalid Assay` |
| `finding` | Human-readable reason for the exception |

Each finding produces one CSV row. A record may produce several rows. The generator writes duplicate and missing-value findings first, followed by date and assay findings; the output is **not guaranteed to be sorted by sample ID**.

## Supplied dataset results

| Measure | Result |
| --- | ---: |
| Research records | 12 |
| Duplicate occurrences | 1 |
| Missing field values | 2 |
| Invalid collection dates | 1 |
| Invalid assay values | 2 |
| Total findings | 6 |

Affected identifiers are `S003`, `S008`, `S009`, `S010`, `S011`, and `S012`.

## Test coverage

The repository currently includes 11 `unittest` tests:

- Three tests compare the existing dataset/report counts and expected identifiers.
- Seven tests check a standalone assay-boundary helper, rather than directly exercising the production validation function.
- One integration test executes both production scripts with a separate temporary dataset, checking the resulting finding count and invalid-assay identifiers.

See the [test evidence matrix](../validation_test_evidence.md) for the recorded baseline.

## Known limitations

The current implementation does not provide configurable field rules, patient-data protections, a database, electronic signatures, a regulated audit trail, or formal GxP validation. Input schema and malformed row handling are limited; Python exceptions may occur for unexpected CSV structures. The script does not establish root causes or correct data.

## Related pages

- [Run the guided tutorial](../tutorials/first-validation.md)
- [Why the checks matter](../explanation/data-integrity.md)
