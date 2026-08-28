# Product scope — Data Cleaning Toolkit v1

## Target customer

This is a self-serve template for freelancers, small ecommerce operators, and
operations or data-admin staff who periodically receive a small-to-medium
order or customer-data table in Excel or CSV form and need a repeatable first
pass before analysis, import, or reporting. The buyer must be able to keep the
column structure shown in the Input tab, or map their source data to it
themselves.

It is not a managed data-cleaning service. The buyer retains control of their
source workbook and decides how to handle every flagged record.

## Customer problem and product outcome

The product reduces the manual first-pass work caused by duplicate record IDs,
blank customer-contact fields, negative quantities inconsistent with an order
status, and mixed or invalid date formats. It makes these conditions visible
row by row and, in Google Sheets, can generate a cleaned copy and change
summary. It flags uncertain dates for review instead of silently assigning a
day/month order.

The outcome is a reviewable starting point for the buyer's own cleanup. It is
not a guarantee that a dataset is complete, correct, legally usable, or ready
for a specific downstream system.

## Delivered files

| File | Buyer use |
| --- | --- |
| `data_cleaning_toolkit.xlsx` | Excel-compatible workbook with Read Me, Input, Cleaned, and Change Log tabs. The Input tab contains 33 synthetic example rows and formula-driven QA flags. |
| `cleaning_script.gs` | Optional Google Apps Script. When the buyer installs it in their own Google Sheet, it creates the cleaned output, row-level date notes, and change summary. |
| `QUICK_START.md` | Buyer instructions for Excel, Google Sheets, date handling, and product limits. |

`LISTING.md`, `PRODUCT_SCOPE.md`, `DELIVERY_PACKAGE.md`, preview images, and
all `.py`/`.mjs` source and test files are internal materials. They are not
part of the buyer ZIP; `DELIVERY_PACKAGE.md` is the authoritative package list.

The included example names, emails, phone numbers, order IDs, and products are
synthetic test values. They are not customer records and must not be presented
as such.

## Supported input contract

The workbook expects one header row followed by data using these fields:
`OrderID`, `OrderDate`, `CustomerName`, `Email`, `Phone`, `Product`,
`Quantity`, `UnitPrice`, `Currency`, and `Status`. The formula QA works in
Excel and Google Sheets. A numeric slash or dash date with two possible
day/month readings is flagged and must be changed to `YYYY-MM-DD`; the product
does not choose one interpretation. The optional automated Cleaned and Change Log output
requires the buyer to import the workbook into Google Sheets and install the
provided Apps Script.

## Explicit exclusions

- No upload, access, retention, or processing of buyer data by AleFrontier.
- No marketplace, payment, email, CRM, database, ERP, or API integration.
- No custom column mapping, custom cleansing rules, data repair, or human
  review service.
- No fuzzy/entity matching, SKU matching, address normalization, validation
  against external data sources, or deduplication beyond exact `OrderID` QA.
- No automatic resolution of ambiguous dates; they remain row-level review
  items until the buyer supplies `YYYY-MM-DD`.
- No Excel macro or Excel-based Run Cleaning automation; that action is only
  available through the optional Google Sheets Apps Script.
- No claim of regulatory, accounting, fraud, or downstream-import compliance.

## Release boundary and approval

This document defines the v1 downloadable product only. Marketplace posting,
payment setup, customer communication, collection of customer files, and any
custom-service add-on require separate explicit human approval. The product is
prepared for Saturday work; no Sunday-only action is scheduled.
