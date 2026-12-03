import csv
import math
from datetime import datetime

input_file = "data/research_samples.csv"
output_file = "reports/validation_exceptions.csv"

with open(input_file, newline="") as file:
    records = list(csv.DictReader(file))

with open(output_file, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "sample_id",
        "validation_category",
        "finding"
    ])

print("EXCEPTION REPORT GENERATOR")
print("--------------------------")
print("Records loaded:", len(records))
print("Report created:", output_file)

seen_ids = set()

with open(output_file, "a", newline="") as file:
    writer = csv.writer(file)

    for record in records:
        sample_id = record["sample_id"]
        if sample_id in seen_ids:
            writer.writerow([
                sample_id,
                "Duplicate ID",
                "Repeated sample identifier"
            ])
        else:
            seen_ids.add(sample_id)

        for field in record:
            if record[field].strip() == "":
               writer.writerow([
                   sample_id,
                   "Missing Data",
                   "Missing value in " + field
               ])

print("Duplicate and missing-data findings added.")

with open(output_file, "a", newline="") as file:
    writer = csv.writer(file)

    for record in records:
        sample_id = record["sample_id"]
        collection_date = record["collection_date"].strip()
        assay_value = record["assay_value"].strip()

        if collection_date != "":
           try:
    
               datetime.strptime(collection_date, "%Y-%m-%d")
           except ValueError:
               writer.writerow([
                   sample_id,
                   "Invalid Date",
                   "Invalid collection date"
               ])
    
        if assay_value != "":
           try:
    
               value = float(assay_value)
    
               if not math.isfinite(value) or not 0 <= value <= 100:
                   writer.writerow([
                       sample_id,
                       "Invalid Assay",
                       "Assay value outside 0-100 range"
                   ])
           except ValueError:
               writer.writerow([
                   sample_id,
                   "Invalid Assay",
                   "Assay value is not numeric"
               ])

print("Date and assay findings added.")
