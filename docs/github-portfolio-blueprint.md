# GitHub Portfolio Blueprint

## Purpose

This blueprint separates public quality evidence from paid deliverables. It
supports both product sales and a data-career portfolio without offering a free
replacement for a paid product.

## Public repository structure

```text
README.md
LICENSE
CHANGELOG.md
examples/
docs/
screenshots/
verify/
```

Use one repository per portfolio project. The representative profile README
links to each repository only after its publication gate passes.

## Public and paid boundary

| Publish | Do not publish |
| --- | --- |
| Synthetic input data and its generation notes | Customer data, personal data, raw exports, or source datasets redistributed without permission |
| Small, non-production example scripts and documented quality rules | Paid workbooks, complete Apps Script files, delivery ZIPs, or formulas that reproduce the paid product |
| Before/after screenshots with synthetic values | API keys, tokens, passwords, certificates, `.env` files, or internal paths |
| Test commands, expected results, limitations, and decision rationale | Private operations records, invoices, sales data, or unpublished commercial strategy |

If an artifact is useful only because it lets a visitor recreate the full paid
product, keep it private. Publish the method, evidence, and a deliberately
limited example instead.

## License decision

Use the MIT License for original code and documentation in each public
portfolio repository. It does not grant rights to third-party data, fonts,
screenshots, trademarks, or paid deliverables. Record each third-party asset's
source and license in `docs/attribution.md`; omit an asset if redistribution
rights are unclear.

## Representative README outline

1. Project name and one-sentence result
2. Problem and intended user
3. Public example versus paid product
4. Synthetic data and schema
5. Method and key decisions
6. Run or recalculation instructions
7. Verification command and expected result
8. Screenshots and observed output
9. Limitations and non-goals
10. License, attribution, and contact or approved links

## Publication gate

1. Copy only public files into a clean repository based on
   `portfolio-public-template/`.
2. Run `powershell -ExecutionPolicy Bypass -File .\verify\prepublish.ps1`.
3. Clone or copy the repository into a clean directory, run the README command,
   and open every relative link and image.
4. Review the diff for customer data, credentials, paid files, and internal
   paths.
5. Obtain human approval before creating a GitHub repository or publishing it.

The automated check detects common accidental inclusions. It is a gate, not a
substitute for the human review in step 4.
