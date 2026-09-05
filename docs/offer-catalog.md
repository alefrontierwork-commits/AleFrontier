# 20 Unique Offer Catalog

Status: Draft for internal review only
Last updated: 2026-08-29
Authority: No marketplace publication, KYC, payment, customer-file intake, or
custom delivery is authorized by this catalog. All displayed prices are
non-binding hypotheses pending the pre-sale price review and human approval.

## Catalog rule

The catalog design contains four Master Products: three implemented products
(Data Cleaning, Budget, and Ecommerce) and one planned product (Automation).
Each has four **different
offer types**: downloadable product, diagnostic, configuration, and fixed-scope
implementation. The resulting 16 individual offers plus four purpose-based
bundles make 20 offers. Basic, Standard, and Premium are pricing tiers within
one offer, not additional offers.

The product scope, buyer outcome, and primary delivery format must differ for
every row. No offer permits credentials, production-system access, or handling
of raw customer data without a separately approved intake process.

## Individual offers (16)

| ID | Master Product / offer | Primary buyer | Fixed scope and exclusions | Draft price tiers (USD, approval required) | Delivery format |
| --- | --- | --- | --- | --- | --- |
| DC-01 | Data Cleanup Toolkit Download | Freelancer or small operations team | Reusable workbook for the documented input columns; no custom rules or data handling | 15 / 29 / 49 | ZIP: `.xlsx`, optional `.gs`, Quick Start |
| DC-02 | Data File Readiness Diagnostic | Operations owner with a sample schema | One sanitized sample or schema review; QA findings and remediation checklist; no data repair | 39 / 69 / 99 | PDF findings report + checklist |
| DC-03 | Data Cleanup Toolkit Setup | Buyer adopting the toolkit | One workbook orientation and up to 10 approved field-label settings; no custom script or source-data processing | 79 / 129 / 199 | Configured copy + setup note |
| DC-04 | Data Cleanup Sprint | Operations owner with one approved input export | One approved file, fixed QA checks, and one QA log; excludes fuzzy matching, external validation, and ongoing support | 400 / 500 / 650 | Cleaned working copy + QA log + handoff note |
| BG-01 | Budget Tracker Download | Individual or household organizer | Reusable personal budget workbook; no financial, tax, or investment advice | 12 / 24 / 39 | ZIP: `.xlsx`, optional `.gs`, Quick Start |
| BG-02 | Budget Workbook Diagnostic | Existing tracker owner | One sanitized workbook-structure review; category, formula, and workflow recommendations only; no financial, tax, or investment advice | 35 / 65 / 95 | PDF findings report + action list |
| BG-03 | Budget Tracker Setup | New tracker adopter | One currency, category list, and monthly budget configuration; excludes transaction entry, financial planning, and financial, tax, or investment advice | 79 / 129 / 199 | Configured workbook + setup note |
| BG-04 | Budget Dashboard Launch | Solo operator setting up a new tracker | One tracker setup, one dashboard check, and one revision; excludes ongoing bookkeeping, financial planning, and financial, tax, or investment advice | 250 / 350 / 450 | Configured workbook + QA checklist |
| EC-01 | Ecommerce Order & Inventory Dashboard Download | Small multi-channel seller | Reusable synthetic-demo dashboard; one documented import layout; no live integrations | 29 / 59 / 99 | ZIP: workbook + import guide |
| EC-02 | Ecommerce Reporting Readiness Diagnostic | Seller preparing an export | One sanitized export-schema review and KPI recommendation (five KPIs or fewer); no reconciliation work | 75 / 125 / 175 | PDF findings report + import checklist |
| EC-03 | Ecommerce Dashboard Setup | Seller using a compatible export | One documented source layout, one KPI set, and one dashboard configuration; no API, marketplace login, or multi-source merge | 149 / 249 / 349 | Configured workbook + setup note |
| EC-04 | Ecommerce Operations Dashboard Sprint | Seller needing one reporting dashboard | One CSV input, five KPIs or fewer, one dashboard, and one QA pass; excludes inventory-system integration | 800 / 1,000 / 1,250 | Workbook + KPI definition + QA log |
| AU-01 | AI Automation Starter Pack Download | Solo operator with repeatable admin work | Prompt set and local script examples; buyer runs them; no hosted automation or credentials | 29 / 59 / 99 | ZIP: prompts, scripts, setup guide |
| AU-02 | Workflow Automation Diagnostic | Team lead with one repeatable workflow | One workflow map, risk review, and automation recommendation; no implementation or system access | 100 / 175 / 250 | Workflow brief + risk checklist |
| AU-03 | Automation Starter Setup | Buyer using a local, approved workflow | One local starter configuration and two documented test cases; no cloud deployment, API keys, or production credentials | 199 / 349 / 499 | Starter package + test record + runbook |
| AU-04 | Fixed Workflow Automation Sprint | Team with one approved workflow | One workflow, one automation path, test scenarios, and operating document; excludes integrations beyond the approved path | 1,000 / 1,500 / 2,000 | Source package + test record + runbook |

### Tier rule

The Basic tier is the smallest complete outcome. Standard adds bounded
configuration or documentation. Premium adds the explicitly listed final QA or
handoff element. A tier may not introduce a new Master Product, an unbounded
revision promise, a credential request, or an undisclosed integration.

## Purpose-based bundles (4)

| ID | Bundle | Primary buyer purpose | Included offers | Exclusions | Price (USD) | Delivery format |
| --- | --- | --- | --- | --- | --- | --- |
| BU-01 | Solo Operations Template Pack | Start a personal or solo-business operating system | DC-01, BG-01, AU-01 | No setup or custom implementation | 49 | Three downloads + bundle start guide |
| BU-02 | Clean Reporting Launch Pack | Prepare one operational dataset and reporting workbook | DC-02, DC-03, EC-03 | No data repair, API, or multi-channel merge | 249 | Findings report, configured workbook, setup notes |
| BU-03 | Ecommerce Visibility Pack | Build a bounded order and inventory reporting view | EC-01, EC-02, EC-04 | No marketplace login, live integration, or ongoing reporting | 799 | Dashboard package + KPI and QA documents |
| BU-04 | Workflow Automation Launch Pack | Assess and implement one approved repeatable workflow | AU-02, AU-03, AU-04 | No cloud deployment, credential use, or additional workflows | 1,199 | Brief, starter package, test record, and runbook |

## Duplication review

| Check | Result | Evidence |
| --- | --- | --- |
| 16 individual offers exist | Pass | IDs DC-01 through AU-04: 4 Master Products × 4 offer types |
| 4 bundles exist | Pass | IDs BU-01 through BU-04 |
| Tier variants are not double-counted | Pass | One ID per offer; three tiers only in the price field |
| Download vs. diagnostic is distinct | Pass | Self-serve reusable asset vs. bounded findings report |
| Diagnostic vs. configuration is distinct | Pass | Assessment/recommendation vs. configured deliverable |
| Configuration vs. implementation is distinct | Pass | Preset/template setup vs. a new fixed-scope operational outcome |
| Each bundle has a distinct buyer purpose | Pass | Solo operations, clean reporting, ecommerce visibility, workflow automation |
| Existing Data Cleaning v1 exclusions preserved | Pass | `DC-01` retains the documented self-serve and no-data-handling boundary |
| Existing Budget Tracker advice boundary preserved | Pass | `BG-01`–`BG-04` explicitly exclude financial, tax, and investment advice |
| Bundle value is positive at Basic tiers | Pass | BU-01: 56 → 49 (12.5%); BU-02: 267 → 249 (6.7%); BU-03: 904 → 799 (11.6%); BU-04: 1,299 → 1,199 (7.7%) |
| Existing collection-bundle price conflict resolved | Pass | Budget listing no longer advertises a collection-bundle price before catalog approval |

## Channel publication mapping

The mapping means **catalog-compatible in principle**, not approved or
published. A `Hold` item requires human approval, account/KYC completion, or a
current policy check before any listing is created. Blog-linked service channels
are deliberately not inferred because their channel list and listing formats
have not yet been evidenced.

### Product-readiness gate

An offer may be mapped to a channel before it is production-ready, but it may
not be drafted for publication, submitted, or published until its Master
Product has a verified buyer delivery package. As of 2026-08-31, DC, BG, and EC
have implemented product deliverables; AU is planned and every AU candidate is
therefore `Hold` regardless of channel compatibility. This gate does not
authorize any marketplace, KYC, payment, or customer-data activity.

| Channel | Catalog-compatible offer types | Initial candidate IDs | Status / constraint | Evidence |
| --- | --- | --- | --- | --- |
| Fiverr | All four types and bundles | DC-01, BG-01, EC-01, AU-01 | Hold: new seller allowance is four active Gigs; packages support three tiers | [Fiverr Gig creation](https://help.fiverr.com/hc/en-us/articles/360010451397-Creating-a-Gig) |
| Upwork Project Catalog | All 20 distinct offers | DC-01–AU-04, BU-01–BU-04 | Hold: up to 20 active catalog projects; use the catalog as the capacity-controlled set | [Upwork Project Catalog](https://support.upwork.com/hc/en-us/articles/360057397533-How-to-create-a-project-in-Project-Catalog) |
| Contra Services | Download, diagnostic, configuration, implementation | DC-01, BG-01, EC-02, AU-02 | Hold: seller eligibility and current service-policy verification needed | Internal channel plan only |
| Freelancer Services | All four types and bundles | DC-01, BG-01, EC-01, AU-01 | Hold: predefined services supported; account and listing review still required | [Freelancer Services](https://www.freelancer.com/support/employer/services/freelancer-services-199066) |
| PeoplePerHour Offers | Downloads and short diagnostics only | DC-01, BG-01, DC-02, BG-02 | Hold: fixed-price offers have a five-day maximum; duplicate offers are prohibited | [PeoplePerHour Offers](https://support.peopleperhour.com/hc/en-us/articles/205217517-Posting-Offers) |
| Kwork | Downloads and fixed-scope services | DC-01, BG-01, EC-04, AU-04 | Hold: country, seller onboarding, and category review needed | [Kwork sellers](https://kwork.com/for-sellers) |
| Legiit | Diagnostics, configurations, implementations | DC-02, BG-03, EC-03, AU-02 | Hold: seller review and withdrawal-account setup required | [Legiit seller support](https://legiit.freshdesk.com/support/solutions/articles/36000391891-how-to-start-selling-on-legiit) |
| ComeUp | Downloads and fixed-scope services | DC-01, BG-01, EC-04, AU-03 | Hold: country eligibility and identity/contact verification required | [ComeUp seller requirements](https://support-en.comeup.com/article/1489-how-do-i-become-a-seller) |
| Truelancer Services | No candidate assigned | — | Hold: current catalog listing and Korea-operation evidence not yet collected | Internal channel plan only |
| Zinn Hub | No candidate assigned | — | Hold: trial channel; listing, payout, and Korea-operation evidence not yet collected | Internal channel plan only |
| Blog-linked service channels | No candidate assigned | — | Hold: channel inventory, disclosure rules, CTA format, and ownership are unknown | Evidence required before mapping |

## Publication queue and next start point

1. Obtain human approval for marketplace account, KYC, payment, and posting
   activities; none is implied by this document.
2. Validate the four catalog Master Product deliverables. AU remains a catalog
   design until its product folder, synthetic examples, and executable
   verification exist; DC, BG, and EC are implemented.
3. Write channel-specific listing copies for the four Fiverr initial candidates
   only after approval. Do not publish them in this task.
4. Build a factual inventory of blog-linked service channels, then add a
   separate mapping row for each. Do not infer a 20-channel total.

## Verification record

- Catalog arithmetic: 16 individual offers + 4 bundles = 20.
- Source review: Data Cleaning v1 and Budget Tracker listing boundaries were
  used for active-product rows; future EC and AU rows remain planned.
- Channel evidence reviewed: 2026-08-29. External evidence supports listing
  mechanics only; it does not prove seller eligibility, KYC completion, payout
  availability, or publication approval.
