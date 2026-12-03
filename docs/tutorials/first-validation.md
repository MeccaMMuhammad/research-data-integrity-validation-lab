# Run your first research data validation

In this tutorial, you'll use Ubuntu and Python to inspect a small fictional laboratory dataset, generate two reports, and check the results with automated tests. By the end, you'll have seen how a command-line workflow can identify records that need review.

This tutorial assumes no previous experience with the project. It does assume that you can open an Ubuntu terminal with Python 3 and Git installed.

## What you'll need

- Ubuntu (including Ubuntu through WSL 2) or another environment with Python 3
- Git and a terminal
- The public [project repository](https://github.com/MeccaMMuhammad/research-data-integrity-validation-lab)

The scripts use Python's standard library; you do not need to install Python packages with `pip`.

## 1. Get the example project

Open an Ubuntu terminal. If you're using WSL 2 on Windows 11, you can launch Ubuntu from the Start menu.

Enter:

```bash
cd ~
git clone https://github.com/MeccaMMuhammad/research-data-integrity-validation-lab.git
cd research-data-integrity-validation-lab
```

The first command takes you to your Linux home directory. `git clone` downloads a copy of the public project. The last command changes into its directory.

Check that you are in the correct location:

```bash
ls
```

You should see `README.md` along with `data`, `scripts`, `reports`, `tests`, and `docs`.

## 2. Explore the example data

Display the CSV file:

```bash
head -n 5 data/research_samples.csv
```

The first row names five fields: `sample_id`, `study_id`, `collection_date`, `assay_value`, and `review_status`.

Count its lines:

```bash
wc --lines data/research_samples.csv
```

The supplied dataset contains 13 lines: one header and 12 synthetic records. It intentionally contains quality issues.

## 3. Run the validation program

In the **repository root** (the directory containing `README.md`), run:

```bash
python3 scripts/validate_samples.py
```

Read the four sections of terminal output. The script checks duplicate IDs, missing values, collection-date formatting, and assay measurements.

For the supplied data, expect:

```text
Total records: 12
Duplicate found: S003
Total duplicate occurrences: 1
Missing value: S008 - collection_date
Missing value: S010 - review_status
Total missing values: 2
Invalid collection date: S011
Total invalid dates: 1
Out-of-range assay value: S009 - -2.5
Out-of-range assay value: S012 - 120.0
Total invalid assay values: 2
Total validation findings: 6
```

The program also writes `reports/validation_summary.txt`.

## 4. Generate the exception report

Run:

```bash
python3 scripts/generate_exceptions.py
cat reports/validation_exceptions.csv
```

The report has one header and six finding rows. It names each affected sample so someone can investigate it. The script flags data; it does not correct or approve records.

## 5. Check the output with tests

Run:

```bash
python3 -m unittest discover -s tests -v
```

The supplied repository has 11 tests: three checks of the original outputs, seven assay boundary-helper tests, and one integration test that executes both production scripts against a separate temporary dataset.

For a successful run, the output ends with something like:

```text
Ran 11 tests in 0.19s

OK
```

The elapsed time varies. The integration test uses a temporary directory and does not overwrite your original CSV.

## 6. Review the reports

Run:

```bash
cat reports/validation_summary.txt
cat reports/validation_exceptions.csv
```

Compare the summary's six findings with the six detailed report rows. A *finding* is not always the same as a *unique affected record*: one record can have multiple issues.

You've now run a complete example of the workflow.

## Next steps

- [Generate and review reports](../how-to/generate-reports.md) for a compact, repeatable procedure.
- [Validation rules reference](../reference/validation-rules.md) to look up how checks work.
- [Data quality and reproducibility](../explanation/data-integrity.md) to understand the design decisions.

> The 0–100 assay range is a fictional rule for testing. It is not a clinical or scientific acceptance limit.
