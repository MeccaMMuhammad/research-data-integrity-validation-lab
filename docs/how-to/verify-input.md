# Verify the source dataset with SHA-256

Use this guide to compare the current source CSV against the fingerprint saved in `reports/input_sha256.txt`. A matching result demonstrates that the bytes are unchanged relative to that saved fingerprint.

## Prerequisites

- Ubuntu or another environment with `sha256sum`
- The project repository checked out locally
- `data/research_samples.csv` and `reports/input_sha256.txt`

Run the commands from the repository root.

## Check the saved fingerprint

```bash
sha256sum -c reports/input_sha256.txt
```

For the unchanged supplied dataset, expect:

```text
data/research_samples.csv: OK
```

If the result is `FAILED`, inspect the file and determine why it differs. Do not replace the saved fingerprint simply to make the check pass.

## Establish a new baseline intentionally

Only after you've intentionally approved a new input version should you create a new fingerprint:

```bash
sha256sum data/research_samples.csv > reports/input_sha256.txt
sha256sum -c reports/input_sha256.txt
```

The first command **replaces** the saved reference hash. Record the reason for a baseline change in your own change-control notes.

## Understand the result

- `OK`: the current file matches the stored hash.
- `FAILED`: the current bytes differ, or a file check has another reported failure.
- A matching hash does **not** establish that the dataset is accurate, who authored it, or whether it was altered before the reference hash was captured.
- A hash file stored next to a dataset is not a tamper-proof audit trail; an actor with write access could change both.

For context, see [Data quality and reproducibility](../explanation/data-integrity.md).
