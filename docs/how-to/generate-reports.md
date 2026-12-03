# Generate and review validation reports

Use this guide to regenerate the text summary and CSV exception report from the supplied synthetic research dataset. It assumes the repository and Python 3 are already available.

## Prerequisites

- A local copy of the project
- Python 3
- A `data/research_samples.csv` file matching the documented schema
- A writable `reports/` directory

**Run commands from the repository root.** Both scripts use relative file paths.

## Regenerate both reports

```bash
python3 scripts/validate_samples.py
python3 scripts/generate_exceptions.py
```

These commands overwrite `reports/validation_summary.txt` and `reports/validation_exceptions.csv`. If you need to retain a previous run, copy the reports elsewhere before rerunning.

## Review the summary

```bash
cat reports/validation_summary.txt
```

For the supplied dataset, the summary includes:

```text
Records reviewed: 12
Duplicate occurrences: 1
Missing values: 2
Invalid dates: 1
Invalid assay values: 2
Total findings: 6
```

## Review record-level findings

```bash
cat reports/validation_exceptions.csv
wc --lines reports/validation_exceptions.csv
```

Expect seven physical lines: one header plus six findings. The CSV reports `sample_id`, `validation_category`, and `finding`.

## Run the project tests

```bash
python3 -m unittest discover -s tests -v
```

For the supplied data and scripts, expect 11 passing tests. The three output verification tests inspect the existing original data and report files, so **regenerate the reports before running them**.

To save the test output:

```bash
python3 -m unittest discover -s tests -v > reports/test_results.txt 2>&1
```

## Troubleshoot common problems

| Symptom | Check |
| --- | --- |
| `FileNotFoundError` for `data/research_samples.csv` | Run commands from the repository root; check that the CSV exists. |
| `FileNotFoundError` or permissions error for `reports/` | Confirm the directory exists and is writable. |
| `SyntaxError` or `IndentationError` | Check Python syntax with `python3 -m py_compile scripts/generate_exceptions.py` and review the indicated line. |
| Fewer findings than expected | Re-run both scripts and inspect the source data; the original fixture should produce six findings. |
| `python: command not found` | Use `python3`. |

These scripts are a demonstration. Their input paths are hardcoded, and the current implementation does not provide an interactive command-line interface or a configurable validation policy.

## Related pages

- [Source-file integrity check](verify-input.md)
- [Dataset and validation rules reference](../reference/validation-rules.md)
- [Conceptual explanation](../explanation/data-integrity.md)
