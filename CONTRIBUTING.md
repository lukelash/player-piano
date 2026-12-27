# Contributing

## Workflow

1. Open an issue describing the problem or the question to answer.
2. Branch from `main`: `feat/…`, `fix/…`, `docs/…`, `hw/…` or `test/…`.
3. Open a pull request. CI must pass before merging.
4. Squash-merge, so `main` has one commit per change.

Commit subjects are imperative and prefixed with a type, for example
`hw: add single-key rig frame`.

## Engineering rules

- **Requirements have IDs.** Refer to them (`REQ-N1`) in issues, tests and PRs.
- **Significant or costly choices get a decision record** in `docs/decisions/`,
  numbered in sequence. Do not rewrite an accepted record; supersede it.
- **Label numbers** as measured, sourced (with a link) or estimated.
- **Use SI units** and put the unit in variable names, such as `force_n`.
- **Test data is kept.** Commit raw CSV files with the test report.

## Hardware files

Circuit changes follow the [hardware workflow](docs/workflow.md).

- Commit the editable CAD source along with STEP or STL exports.
- Commit schematics with a PDF export and record the board revision.
- Add every purchased part to `hardware/bom.csv`.
- Tag fabricated revisions, for example `hw-rig-v1.0`.
