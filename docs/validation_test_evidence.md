
# Research Data Validation - Test Evidence

## Test Environment
- OS: Ubuntu Linux on WSL 2
- Language: Python 3
- Dataset: Synthetic laboratory records
- Records reviewed: 12

## Validation Test Matrix

This matrix records the observed behavior of the supplied synthetic dataset and output files. TC-01 through TC-06 describe expected data-quality findings; they are **not** six separate `unittest` test methods. Automated test coverage is described below.

| Test ID | Test Case | Expected | Actual | Status |
|---|---|---|---|---|
| TC-01 | Duplicate ID | S003 | S003 | PASS |
| TC-02 | Missing date | S008 | S008 | PASS |
| TC-03 | Missing review | S010 | S010 | PASS |
| TC-04 | Invalid date | S011 | S011 | PASS |
| TC-05 | Negative assay | S009 | S009 | PASS |
| TC-06 | High assay | S012 | S012 | PASS |
| TC-07 | Record count | 12 | 12 | PASS |
| TC-08 | Exception count | 6 | 6 | PASS |
| TC-09 | Automated tests | 11 pass | 11 pass | PASS |
| TC-10 | SHA-256 check | OK | OK | PASS |

## Issues Resolved
- Python indentation error in assay validation
- Missing exceptions due to loop indentation
- File opened without write permission mode
- Missing parenthesis in exception generator
- Test syntax and indentation errors

## Automated Test Coverage

Eleven automated tests passed:
- 3 output verification tests of the supplied dataset and generated report
- 7 standalone assay boundary helper tests (not tests of the production functions)
- 1 production workflow integration test that runs both scripts against a temporary dataset

The integration test executes both production
scripts using a separate temporary dataset.

The integration fixture includes a repeated ID, a missing value,
an invalid date, and invalid assay inputs including NaN and infinity.
The integration test **asserts** that six exception rows are produced
and that the invalid-assay sample IDs are `A02`, `A03`, and `A05`.
It does not separately assert every other exception category.

The original dataset remains unchanged.

The integration test checks a defined set of synthetic scenarios; it does not exhaustively test all input schemas, failure paths, or operating environments.

These tests demonstrate educational software verification, not formal GxP validation.

For step-by-step execution, see the [work instruction](validation_work_instruction.md). For detailed rule definitions and limitations, see the [validation reference](reference/validation-rules.md).


## Conclusion
All listed checks produced the expected results
using the synthetic research dataset.

These checks demonstrate educational QA/UAT
techniques. They do not establish formal
GxP validation or regulatory compliance.
