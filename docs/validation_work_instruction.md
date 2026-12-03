
# Research Data Validation Work Instruction

## 1. Purpose
To identify data-quality exceptions in a synthetic
research sample dataset using Ubuntu and Python.

## 2. Scope
This procedure is for educational testing only.
No actual patient or proprietary data is used.

## 3. Prerequisites
- Ubuntu Linux
- Python 3
- Research sample CSV file
- Validation scripts

## 4. Procedure

### Step 1: Open the project
cd ~/research-data-validation-lab

### Step 2: Validate the dataset
python3 scripts/validate_samples.py

### Step 3: Generate exception details
python3 scripts/generate_exceptions.py

### Step 4: Run automated tests
python3 -m unittest discover -s tests -v

### Step 5: Review reports
cat reports/validation_summary.txt
cat reports/validation_exceptions.csv

## 5. Expected Results
- 12 sample records reviewed
- 6 validation findings identified
- 11 automated tests passed (3 output verification, 7 boundary helper, 1 integration)

## 6. Exception Handling
Flag invalid records for investigation.
Do not automatically change source records.

## 7. Limitations
Synthetic data only. Not a validated GxP system.
