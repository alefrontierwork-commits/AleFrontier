# TASK-2026-SYNTHETIC-CSV-SAMPLE-DATA: Public synthetic CSV sample

## Goal

Create a reproducible, public-safe CSV fixture for the Data Cleaning Toolkit
portfolio example, with deliberate data-quality cases and executable evidence.

## Scope

- In scope: a synthetic CSV, its deterministic generator, validation script,
  profile documentation, and this completion record.
- Out of scope: changes to the paid-product ZIP, customer data, public
  publication, marketplace actions, and any live data source.

## Inputs and evidence

- Relevant files: `PRODUCT_SCOPE.md`, `QUICK_START.md`,
  `docs/obsidian-updates/GithubStart 업로드 및 제작.md`, and
  `portfolio-public-template/verify/prepublish.ps1`.
- Required evidence: reproducible CSV generation; validation of schema,
  synthetic identifiers, reserved email domain, and documented quality cases;
  repository harness verification.

## Acceptance criteria

- [x] A standalone CSV contains only invented sample data and the documented
  ten-column input contract.
- [x] Generator and validator make the fixture and its quality profile
  reproducible.
- [x] Documentation records file paths, decision boundary, observed counts,
  verification commands, and the next task input.
- [x] `scripts/harness_check.ps1` passes.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW
- External action required: NO. Public publication remains human-approved.
- Sensitive-data handling: Only self-generated synthetic values; no customer
  records, credentials, or redistributed public-dataset rows.

## Forbidden

- Do not add the paid workbook, Apps Script, or delivery ZIP to the public
  portfolio template.
- Do not publish or upload any artifact.
- Do not access credentials or customer data.

## Completion record

- Status: COMPLETE
- Files changed: `portfolio-public-template/examples/generate_synthetic_messy_orders.py`,
  `portfolio-public-template/examples/synthetic_messy_orders.csv`,
  `portfolio-public-template/examples/validate_synthetic_messy_orders.py`,
  `portfolio-public-template/examples/SYNTHETIC_MESSY_ORDERS.md`, and this
  task record.
- Decision: Keep the public fixture outside the paid-product ZIP. Use reserved
  `example.test` email addresses and `SYN-` identifiers to make the synthetic
  boundary inspectable.
- Verification command and result:
  - `phi-worker/.venv/Scripts/python.exe portfolio-public-template/examples/generate_synthetic_messy_orders.py`
    — wrote 16 synthetic rows.
  - `phi-worker/.venv/Scripts/python.exe portfolio-public-template/examples/validate_synthetic_messy_orders.py`
    — passed: 16 rows, 10 columns, 1 duplicate row, 2 missing-email rows, 1
    suspicious negative quantity, and 2 ambiguous slash dates.
  - `powershell -ExecutionPolicy Bypass -File .\portfolio-public-template\verify\prepublish.ps1`
    — passed.
  - `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1`
    — passed: 10 required artifacts and policy links verified.
  - `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1`
    — passed: 170 passed, 1 skipped in 17.23s. The sandboxed attempt could
    not remove the isolated pytest directory (WinError 5); the same standard
    command was rerun outside that restriction and completed successfully.
- Evidence produced: The CSV, deterministic generator, profile validator, and
  usage/boundary documentation.
- Remaining risks: The fixture demonstrates only specified first-pass cases;
  it is not representative of every source-system schema or real-world data
  distribution.
- Next action: Use `synthetic_messy_orders.csv` in the scheduled workbook
  input/cleaning/result-sheet walkthrough, then record the before/after result
  without changing the public fixture's documented cases.
- Confidence: HIGH after recorded verification passes.
