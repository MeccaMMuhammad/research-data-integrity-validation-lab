# Research Data Validation Work Instruction

## 1. Purpose

Identify data-quality exceptions in a synthetic research sample dataset using Ubuntu and Python.

## 2. Scope

This procedure is an educational portfolio work instruction. It uses no actual patient, laboratory, or proprietary company data. It does not constitute an approved GMP SOP or a validated GxP workflow.

## 3. Prerequisites

- Ubuntu Linux (including Ubuntu running through WSL 2)
- Python 3
- A local copy of the [project repository](https://github.com/MeccaMMuhammad/research-data-integrity-validation-lab)
- The provided `data/research_samples.csv` file
- Write access to the `reports/` directory

## 4. Procedure

### Step 1: Open the project directory

For a new clone of the published repository, run:

```bash
cd ~
git clone https://github.com/MeccaMMuhammad/research-data-integrity-validation-lab.git
cd research-data-integrity-validation-lab
```

If you already cloned the repository, **do not clone it again**. Navigate to the existing local directory instead. For example, the original development environment uses:

```bash
cd ~/research-data-validation-lab
```

Confirm you are in the repository root (the folder containing `README.md`, `data/`, and `scripts/`):

```bash
ls
```

All following commands must run from that root directory because the scripts use relative paths.

### Step 2: Validate the dataset

```bash
python3 scripts/validate_samples.py
```

The script prints the findings and **overwrites** `reports/validation_summary.txt`.

### Step 3: Generate the exception report

```bash
python3 scripts/generate_exceptions.py
```

The script **overwrites** `reports/validation_exceptions.csv`. Preserve a separate copy before rerunning if you need previous outputs.

### Step 4: Run automated tests

```bash
python3 -m unittest discover -s tests -v
```

The original fixture is expected to produce 11 passing tests, with the specific coverage described in [Automated testing and evidence](validation_test_evidence.md).

### Step 5: Review the reports

```bash
cat reports/validation_summary.txt
cat reports/validation_exceptions.csv
```

The source CSV is not modified by either reporting script.

## 5. Expected results for the supplied dataset

- 12 synthetic sample records reviewed
- Six findings recorded: one duplicate occurrence, two missing values, one invalid collection date, and two invalid assay values
- Six CSV exception rows plus a header
- 11 automated tests passed: three output verification tests, seven standalone boundary-helper tests, and one integration test executing both production scripts

**Coverage qualification:** Eleven passing tests are evidence of the specific behaviors tested—not proof of comprehensive software verification or regulatory validation.

## 6. Exception handling

Flag invalid records for investigation. Do not automatically change source records or assume that an identified exception establishes its root cause.

For the exact field rules and output schema, use the [Validation rules reference](reference/validation-rules.md). For targeted operational troubleshooting, use [Generate and review validation reports](how-to/generate-reports.md). For the reasons behind these checks, see [Data quality and reproducibility](explanation/data-integrity.md).

## 7. Limitations and related documentation

The dataset is synthetic; the project is not a validated GxP system and does not include controlled approval, electronic signatures, or a regulated audit trail.

- [Documentation home — Diátaxis navigation](index.md)
- [Tutorial — Run your first validation](tutorials/first-validation.md)
- [QA/UAT test evidence](validation_test_evidence.md)
