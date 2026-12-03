# Data quality and reproducibility in a research validation workflow

Research and laboratory teams depend on records that can be interpreted, linked to a study, and reviewed consistently. In this educational project, Ubuntu and Python are used to identify discrepancies in fictional sample data and produce reports that support human review.

This page explains the design choices rather than giving instructions to run the scripts.

## Why detect exceptions instead of correcting source data?

The dataset deliberately includes a duplicate sample identifier, missing fields, a malformed collection date, and unexpected measurements.

An automated tool can reliably *flag* many such patterns. It cannot determine whether a repeated identifier is an accidental duplicate, a legitimate repeat measurement, or a mapping problem without more domain context.

For this reason, the scripts leave the input dataset unchanged. A person reviewing a finding would need to follow the relevant laboratory or research process to investigate and document any correction.

## Why are there two reports?

The text summary provides a quick overview: number of records reviewed and number of findings by category. The CSV exception report identifies which sample IDs need attention and why.

The distinction between *findings* and *records* matters. One record can have multiple problems, so a total of six findings does not generally mean six unique records. In the supplied example, the six findings happen to affect six identifiers.

## Why are the test cases intentionally incorrect?

Known defects in synthetic data provide a predictable baseline. If a validator should flag a missing collection date, the test fixture needs a record whose date is intentionally empty.

This lets a reviewer compare expected and actual output. A successful program exit alone is not sufficient evidence of correct behavior: during development, an indentation issue allowed the exception generator to run while omitting two expected findings.

That defect illustrates why output checks are necessary alongside syntax checks and integration testing.

## What do boundary tests demonstrate?

For the fictional assay rule, values of 0 and 100 are accepted. Values below 0 or above 100 should be flagged. Non-finite values such as `nan` and `inf` also need explicit handling because Python can convert those strings to floating-point values.

The project tests these cases in two complementary ways: a lightweight test helper exercises individual boundary values, and a temporary-data integration test runs the actual reporting scripts. The helper tests alone are not evidence of the production code's behavior.

## What can a SHA-256 check establish?

A SHA-256 digest helps answer a narrow question: *does this file match the bytes used when the digest was saved?*

It does not verify the truth of the research record, identify its author, or protect against someone modifying both the file and its stored digest. It complements, but does not replace, access controls, traceability procedures, and appropriate governance.

## Why use Ubuntu and simple tools?

A terminal-based workflow makes the input, commands, scripts, and outputs visible and reproducible. Git versions project files; Python's standard library makes the example lightweight; and Markdown provides maintainable documentation that can live beside the code.

This is relevant to scientific computing and research technology without claiming that the lab reproduces a production LIMS, clinical research platform, or validated pharmaceutical quality system.

## What this project does not establish

This is a synthetic portfolio demonstration, not a real laboratory validation package. It has no institutional approval, validated operational requirements, controlled environment, regulatory audit trail, or electronic signatures. Its tests demonstrate specific behaviors only.

For exact field behavior, consult the [validation rules reference](../reference/validation-rules.md). For a guided hands-on exercise, start with the [tutorial](../tutorials/first-validation.md).
