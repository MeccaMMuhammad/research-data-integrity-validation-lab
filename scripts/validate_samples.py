import csv
import math
from datetime import datetime

file_path = "data/research_samples.csv"

with open(file_path, newline="") as file:
    reader = csv.DictReader(file)
    records = list(reader)

print("RESEARCH DATA VALIDATION LAB")
print("----------------------------")
print("Total records:", len(records))
print("Dataset loaded successfully.")
print()
print("DUPLICATE SAMPLE ID CHECK")
print("-------------------------")

seen_ids = set()
duplicate_count = 0

for record in records:
    sample_id = record["sample_id"]

    if sample_id in seen_ids:
        print("Duplicate found:", sample_id)
        duplicate_count += 1
    else:
         seen_ids.add(sample_id)

print("Total duplicate occurrences:", duplicate_count)

print()
print("MISSING DATA CHECK")
print("------------------")

missing_count = 0

for record in records:
    sample_id = record["sample_id"]

    for field in record:
        if record[field].strip() == "":
           print("Missing value:", sample_id, "-", field)
           missing_count += 1

print("Total missing values:", missing_count)

print()
print("COLLECTION DATE VALIDATION")
print("--------------------------")

invalid_date_count = 0

for record in records:
    sample_id = record["sample_id"]
    collection_date = record["collection_date"].strip()

    if collection_date == "":
        continue

    try:
        datetime.strptime(collection_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid collection date:" , sample_id)
        invalid_date_count += 1

print("Total invalid dates:", invalid_date_count)

print()
print("ASSAY VALUE VALIDATION")
print("----------------------")

invalid_assay_count = 0

for record in records:
    sample_id = record["sample_id"]
    assay_value = record["assay_value"].strip()

    if assay_value == "":
        continue

    try:
        value = float(assay_value)

        if not math.isfinite(value) or not 0 <= value <= 100:
            print("Out-of-range assay value:", sample_id, "-", value)
            invalid_assay_count += 1

    except ValueError:
       print("Invalid assay format:", sample_id)
       invalid_assay_count += 1

print("Total invalid assay values:", invalid_assay_count)

print()
print("VALIDATION SUMMARY")
print("------------------")

total_issues = (
    duplicate_count
    + missing_count
    + invalid_date_count
    + invalid_assay_count
)

print("Records reviewed:", len(records))
print("Total validation findings:", total_issues)

report_path = "reports/validation_summary.txt"

with open(report_path, "w") as report:
    report.write("RESEARCH DATA VALIDATION REPORT\n")
    report.write("--------------------------------\n")
    report.write(f"Records reviewed: {len(records)}\n")
    report.write(f"Duplicate occurrences: {duplicate_count}\n")
    report.write(f"Missing values: {missing_count}\n")
    report.write(f"Invalid dates: {invalid_date_count}\n")
    report.write(f"Invalid assay values: {invalid_assay_count}\n")
    report.write(f"Total findings: {total_issues}\n")

print("Report saved to:", report_path)
