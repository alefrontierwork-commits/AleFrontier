# Data Cleaning Toolkit v1 — Marketplace launch pack

Status: draft prepared for human review. Nothing in this document authorizes an account action, publication, payment setup, or customer-data intake.

## Recommended first offers

| Channel | Offer | Price proposal | Why it is distinct |
| --- | --- | ---: | --- |
| Gumroad | Data Cleaning Toolkit v1 download | USD 29 | Immediate delivery of the verified three-file buyer ZIP. |
| Fiverr | Data Cleaning Toolkit Setup | USD 79 / 129 / 199 | A bounded setup service, not a resold download: buyer selects settings and receives a configured workbook and setup note. |

The download has one complete scope, so it should use one price rather than artificial Basic/Standard/Premium variants. The Fiverr service may use three tiers only when the selected category supports packages and the seller dashboard confirms the required fields and minimums.

## Gumroad listing draft — DC-01

### Product name

Excel & CSV Data Cleaning Toolkit

### Price

USD 29. Use one price for the complete v1 package. Do not add a discount or bundle until the first 14 days of visitor and conversion data exist.

### Short description

Clean up recurring Excel or CSV exports with a reusable workbook that flags duplicate IDs, missing contact fields, inconsistent dates, and quantity/status conflicts.

### Full description

Messy order or customer exports slow down reporting and imports. This reusable Excel-compatible workbook gives you a clear first-pass cleanup workflow without uploading your data anywhere.

What it checks:

- Exact duplicate OrderIDs
- Missing OrderIDs, names, or emails
- Mixed, invalid, and ambiguous dates
- Negative quantities that do not match Returned or Cancelled status

What you receive:

- Excel-compatible QA workbook for up to 1,000 formula-checked data rows
- Optional Google Sheets Apps Script that creates Cleaned and Change Log tabs
- Quick Start guide

How it works:

1. Paste a compatible table into the Input tab.
2. Select a date convention in Settings, or retain REVIEW for ambiguous dates.
3. Review row-level QA flags. In Google Sheets, optionally run the included script for a cleaned copy and change summary.

Your data stays in your own workbook. This is a self-serve template; it does not provide custom column mapping, fuzzy matching, external validation, managed data cleaning, or Excel macro automation.

The included examples are synthetic demonstration data.

### Search terms

excel data cleaning, csv cleanup, duplicate remover, data quality, google sheets automation

### Buyer receipt / delivery note

Thank you for your purchase. Download the ZIP, open QUICK_START.md first, then work from a copy of the workbook. Use REVIEW for ambiguous slash or dash dates unless you know the entire table follows MM/DD or DD/MM.

## Fiverr listing draft — DC-03

### Gig title

I will set up your Excel data cleaning workbook for recurring CSV exports

### Category decision

Choose the closest available data, spreadsheet, or data-entry service category in the live seller dashboard. Confirm category requirements and package minimums before saving; category selection cannot be changed after publication on Fiverr.

### Packages

| Tier | Price proposal | Delivery | Included |
| --- | ---: | ---: | --- |
| Basic — Workbook Setup | USD 79 | 3 days | One date convention and one workbook orientation call or written setup note; no customer data sent to AleFrontier. |
| Standard — Field Setup | USD 129 | 4 days | Basic plus up to 10 approved field-label settings in a template copy; no custom script or source-data processing. |
| Premium — Setup + QA Handoff | USD 199 | 5 days | Standard plus a final template QA checklist and handoff note. |

Each tier includes one consolidated correction round for a setup issue reported within seven calendar days. New source columns, mappings, rules, integrations, or data-cleaning work require a separate scoped offer.

### Description

I will help you configure a reusable Excel-compatible data-cleaning workbook for recurring CSV or spreadsheet exports.

This setup is for the documented template columns: OrderID, OrderDate, CustomerName, Email, Phone, Product, Quantity, UnitPrice, Currency, and Status. You keep control of your data. Please do not send raw customer records, credentials, or production-system access.

The workbook flags duplicate IDs, missing contact fields, mixed or ambiguous dates, and quantity/status conflicts. Google Sheets users may optionally install the included Apps Script to create a cleaned copy and change summary.

I do not provide custom data repair, custom column mapping, fuzzy matching, external validation, API integrations, Excel macros, or compliance guarantees.

### Buyer requirements

1. Confirm that you can map your export to the ten documented columns.
2. State whether your table uses MM/DD, DD/MM, or should retain REVIEW for ambiguous dates.
3. State whether you use Excel only or Google Sheets with the optional Apps Script.
4. Do not upload customer records, credentials, or API keys. Use the provided synthetic sample or a column-header list for questions before purchase.

### FAQ

**Does this clean my customer file for me?**  No. This is a reusable template setup. You keep and process your own file.

**Can I use it with CSV?**  Yes. Open or import the CSV into Excel or Google Sheets, then use the documented columns.

**Will it guess ambiguous dates?**  No. REVIEW keeps ambiguous numeric dates visible for correction. You may choose MM/DD or DD/MM for a table-wide rule.

**Can you support different columns?**  The v1 setup requires the documented ten columns. Custom mapping is outside this Gig.

**Does it work in Excel?**  Formula QA works in Excel. The optional Run Cleaning menu requires Google Sheets and the included Apps Script.

**How many rows are supported?**  Formula QA covers rows 2 through 1001. The Google Sheets script can write larger cleaned outputs, but additional rows do not receive workbook formula flags.

**Do you need access to my systems?**  No. Do not share credentials, production access, or raw customer data.

**What is a revision?**  One consolidated correction round for the agreed setup scope; new rules or columns require a new scoped offer.

## Media plan

1. Create a 1280 × 769 cover image: "Clean recurring Excel and CSV exports" with three claims only: duplicate IDs, mixed dates, missing fields.
2. Export a 1280 × 769 crop of the synthetic Input/QA Flag preview with a visible "Synthetic sample data" label.
3. Use the Read Me preview as the third image after checking its text at marketplace display size.

Prepared local cover asset: `listing-cover-v1.png` (1280 × 769 px; SHA-256
`1D36E925A97B38D5598D56DB4C0D13B1AD97836F88C30A8ED90E908BA0504C3D`). It is
a text-free raw-data → validation → clean-output visual so the marketplace
listing title remains the authoritative product claim.

Do not use customer data, third-party logos, copied marketplace imagery, or unsupported claims. Fiverr requires at least one owned image and supports up to three images; keep the final gallery within the live dashboard's current requirements.

## Publication gate

Before any publication, confirm all of the following in the seller dashboard:

- seller account, identity, payout, and tax requirements are completed by the account owner;
- the selected category accepts the offered service and package configuration;
- the live price, delivery time, revision count, and requirements match this document;
- ZIP has been extracted and opened from a fresh location;
- the manual Google Sheets release check has passed on synthetic data.
