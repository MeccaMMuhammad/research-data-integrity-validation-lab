# Documentation

Use this documentation for the **Research Data Integrity & Validation Lab**, an educational Ubuntu and Python project using synthetic laboratory sample data.

The pages follow the [Diátaxis framework](https://diataxis.fr/): choose the kind of help you need rather than reading every page in order.

## Tutorials

Learn by completing a guided exercise.

- [Run your first research data validation](tutorials/first-validation.md) — clone the project, run its scripts, and examine six known findings.

## How-to guides

Complete a specific task when you already know the basic workflow.

- [Generate and review validation reports](how-to/generate-reports.md) — recreate the summary and record-level exception reports.
- [Verify the source dataset](how-to/verify-input.md) — use a saved SHA-256 fingerprint to check whether the file has changed.

## Reference

Look up factual information about supported fields and behavior.

- [Dataset, validation rules, and outputs](reference/validation-rules.md) — CSV schema, rule definitions, command requirements, and output formats.

## Explanation

Understand the reasoning behind the approach.

- [Data quality and reproducibility](explanation/data-integrity.md) — why exceptions, checksums, and test evidence matter, and what they do not establish.

## Additional project documents

- [SOP-style work instruction](validation_work_instruction.md) — one end-to-end procedure, with direct links to the task guide, rule reference, and QA/UAT evidence.
- [QA/UAT evidence matrix](validation_test_evidence.md) — recorded expected and actual results, with test coverage qualifications.
- [Project README](../README.md)

## Verification scope

The supplied synthetic dataset produces six reported findings, and the current suite has 11 passing automated tests: three tests of existing data and report outputs, seven tests of a standalone boundary-check helper, and one integration test that runs both production scripts against a temporary dataset. These results do **not** constitute exhaustive verification or formal GxP validation. See [Validation rules and test coverage](reference/validation-rules.md#test-coverage) for details.

> This is an independent portfolio project, not official Canonical or Ubuntu documentation. The data is synthetic, and the software is not a validated GxP system.
