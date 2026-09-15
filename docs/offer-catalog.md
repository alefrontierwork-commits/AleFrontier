# 20 Unique Offer Catalog

Status: Draft for internal review only
Last updated: 2026-09-10
Authority: No marketplace publication, KYC, payment, customer-file intake, or
custom delivery is authorized by this catalog. All displayed prices are
non-binding hypotheses pending the pre-sale price review and human approval.

## Catalog rule

The catalog design contains four Master Products: three implemented products
(Data Cleaning, Budget, and Ecommerce) and one prototype product (Automation).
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
| BG-04 | Budget Dashboard Launch | Solo operator needing a new reporting view | One template-derived dashboard with new summary formulas/views and one revision; excludes ongoing bookkeeping, financial planning, and financial, tax, or investment advice | 250 / 350 / 450 | Custom summary workbook + QA checklist |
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

### Bounded tier specifications (2026-09-05 internal design)

Prices in the individual table correspond to Basic / Standard / Premium below.
Higher tiers include the previous tier unless a numeric limit replaces it.
These are design targets, not evidence that tier-specific files already exist.
Every download includes the instructions required to use it safely. Additional
guides are self-serve material, never seller configuration or consulting.

| Offer ID | Basic | Standard addition / replacement | Premium addition / replacement |
| --- | --- | --- | --- |
| DC-01 | Existing v1 workbook, optional script, Quick Start; 1,000 formula-QA rows | Self-serve field-mapping worksheet for the same 10 columns | Ecommerce returned/cancelled-order QA example guide; no SKU matching |
| DC-02 | One schema, at most 10 columns and 100 sanitized rows; findings | Up to 500 rows; rule-to-column matrix | Up to 1,000 rows; prioritized remediation checklist |
| DC-03 | One template; date convention and up to 5 source-field mapping notes | Up to 10 mapping notes, synthetic import example | Five synthetic acceptance cases and handoff checklist |
| DC-04 | One compatible file, up to 1,000 rows and 10 columns; approved exact-ID/date/blank QA rules | Up to 5,000 rows using script; no formula-QA claim beyond 1,000 | Up to 10,000 rows; reconciliation of input, retained, duplicate and review counts |
| BG-01 | Tracker, dashboard, synthetic sample and essential instructions | Optional quick-entry script and dashboard review guide | Self-serve category/budget worksheet and customization guide |
| BG-02 | One workbook, up to 3 sheets and 10 distinct formula patterns | Up to 5 sheets and 20 formula patterns | Up to 30 formula patterns; prioritized repair specification |
| BG-03 | Existing template, one currency, 5 categories and buyer-supplied monthly targets | Up to 10 categories | Up to 20 categories and five synthetic QA cases; no new formulas or charts |
| BG-04 | One template-derived dashboard with 1 new category-summary view; up to 20 categories and 1,000 synthetic/demo rows | Up to 2 new summary views | Up to 3 new summary views plus formula lineage; no bookkeeping or advice |
| EC-01 | Existing dashboard, essential import instructions and synthetic order/inventory data | Worked self-serve setup guide | KPI/QA guide and import-layout reference |
| EC-02 | One order-export schema, at most 20 columns; up to 3 KPI definitions | Inventory-schema review, at most 10 columns; up to 5 KPIs | Up to 100 sanitized sample rows per input and gap checklist |
| EC-03 | Existing five-KPI template; one compatible order layout and static inventory list; currency/month settings | Up to 10 field-mapping notes, no new importer | Five synthetic dashboard acceptance cases and handoff checklist |
| EC-04 | One order CSV layout, up to 1,000 rows and 20 columns; one custom summary view, up to 3 KPIs | Up to 5 KPIs | Ten synthetic acceptance cases and KPI lineage; no live inventory integration |
| AU-01 | One workflow template, local checker example and essential guide | Ten task prompts with synthetic input/output examples | Five failure-case examples and troubleshooting guide |
| AU-02 | One workflow, up to 5 steps; workflow map and risks | Up to 10 steps with feasibility matrix | Prioritized implementation specification and five acceptance scenarios |
| AU-03 | Configure existing local checker for one workflow; no new code; two test cases | Five test cases and parameter reference | Ten test cases and recovery checklist |
| AU-04 | Implement one new local file-processing path, one input/output schema, up to 1,000 records; five tests | Ten tests with error handling | Fifteen tests, rollback instructions and operator handoff; no cloud/API path |

Service limits apply to one order, not per revision. Each service includes one
consolidated correction round within the agreed scope, requested within seven
calendar days of delivery. New sources, rules, views or workflows require a new
scope agreement. Diagnostics inspect, setups configure existing behavior, and
implementations produce changed data or new code/formulas. DC-03 mapping notes
do not rename the toolkit's contract headers or implement a custom importer.
BG-04 explicitly creates new summary formulas/views; ordinary category setup
alone belongs to BG-03. EC-03 uses the existing dashboard; EC-04 creates a new
reporting view. All budget tiers exclude financial, tax and investment advice.

Planning lead times from complete approved requirements: downloads one calendar
day on service marketplaces (automatic delivery only where supported),
diagnostics 4 calendar days, setups 7 calendar days, implementations 14 calendar
days. Reserve a Sunday-free delivery slot before accepting an order; do not
offer an unavailable deadline. Bundles use 1 / 14 / 21 / 21 calendar days in ID
order. Times and prices require pre-sale capacity review.

## Purpose-based bundles (4)

| ID | Bundle | Primary buyer purpose | Included offers | Exclusions | Price (USD) | Delivery format |
| --- | --- | --- | --- | --- | --- | --- |
| BU-01 | Solo Operations Template Pack | Start a personal or solo-business operating system | DC-01, BG-01, AU-01 | No setup or custom implementation | 49 | Three downloads + bundle start guide |
| BU-02 | Clean Reporting Launch Pack | Prepare one operational dataset and reporting workbook | DC-02, DC-03, EC-03 | No data repair, API, or multi-channel merge | 249 | Findings report, configured workbook, setup notes |
| BU-03 | Ecommerce Visibility Pack | Build a bounded order and inventory reporting view | EC-01, EC-02, EC-04 | No marketplace login, live integration, or ongoing reporting | 799 | Dashboard package + KPI and QA documents |
| BU-04 | Workflow Automation Launch Pack | Assess and implement one approved repeatable workflow | AU-02, AU-03, AU-04 | No cloud deployment, credential use, or additional workflows | 1,199 | Brief, starter package, test record, and runbook |

Bundles include the **Basic** tier of each referenced offer, once each; there
are no implicit Standard/Premium upgrades. BU-02 delivers both the configured
cleanup template and ecommerce workbook. BU-03 delivers the reusable template,
diagnostic and custom reporting view; the template is not billed twice as a
second custom dashboard. BU-04 delivers an independently reusable configured
starter plus a new workflow path; internal setup needed to build the path is
not a second paid configuration. One correction round covers the whole bundle.
Bundles are overlapping packages, not four new software products; publish a
bundle alongside its components only if the channel permits that distinction.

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

The mapping means **internal candidate selection**, not confirmed policy eligibility, approved or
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

### Current 13-channel allocation overlay (2026-09-05)

This overlay supersedes candidate eligibility claims in the older table above.
The 13 named channels follow `channel-account-status.md`; blog traffic is not a
fourteenth sales account. `Candidate` is a scope-based inference, not a statement
that a marketplace accepts every download or bundle. No allocation is active.

| Channel | Candidate IDs | Allocation state / evidence needed |
| --- | --- | --- |
| Fiverr | DC-02, BG-01, EC-01, AU-01 | HOLD: use DC-02 as the initial service candidate; account, category, KYC and payout evidence required |
| Upwork Project Catalog | DC-02, BG-03, EC-03, AU-02 | HOLD: service-first shortlist; downloadable-only and bundle eligibility unconfirmed |
| Contra Services | DC-02, BG-03, EC-03, AU-02 | HOLD: service-format and account evidence required |
| Freelancer Services | DC-02, BG-03, EC-03, AU-02 | HOLD: category and account evidence required |
| PeoplePerHour Offers | DC-02, BG-02, EC-02, AU-02 | HOLD: diagnostics only, four-day promise subject to available slot; no duplicate variants |
| Kwork | DC-02, BG-03, EC-03, AU-02 | HOLD: category, country and account evidence required |
| Legiit | DC-02, BG-03, EC-03, AU-02 | HOLD: official eligibility and account evidence required |
| ComeUp | DC-02, BG-03, EC-03, AU-02 | HOLD: category and account evidence required |
| Truelancer Services | — | UNKNOWN: no allocation before service-format evidence |
| Zinn Hub | — | UNKNOWN: no allocation before listing/payout evidence |
| 크몽 | DC-02, BG-03, EC-03 | HOLD: Korean service copy, category and account evidence required |
| Gumroad | DC-01, BG-01, EC-01, AU-01, BU-01 | HOLD: proposed download channel; current product-policy evidence and account readiness required |
| 오투잡 | — | UNKNOWN: no allocation before official service-format evidence |

Official sources checked on 2026-09-05: [Fiverr creation](https://help.fiverr.com/hc/en-us/articles/360010451397-Creating-a-Gig)
states four new-seller Gigs and up to three packages; this does not establish
download-category eligibility. [PeoplePerHour policy](https://support.peopleperhour.com/hc/en-us/articles/205218267-Offers-posting-policies)
requires delivery within five days and prohibits duplicate service variants.
Its download-only eligibility was not established, so those candidates were
removed. Gumroad's product-help URL returned no readable text; no policy claim
was inferred. Other older policy citations were not reverified in this pass.

### Product and offer readiness

- DC: workbook, delivery ZIP, formula parity, Apps Script regressions and
  product-integrity checks passed in the Evidence12 two-stage review. The
  historical P1 findings TK-001/002 are now covered by automated regressions
  and marked closed in `../products/01-data-cleaning-toolkit/ISSUES_AND_IMPROVEMENTS.md`.
  DC-01 remains on hold for a manual native Google Sheets release check, seller
  account/KYC/payout readiness, and explicit price/media/publication approval.
- BG and EC: implemented base workbooks; tier-specific guides and every custom
  service still need package-level acceptance checks before sale.
- AU: prototype files exist in `../products/04-ai-automation-starter/`; folder
  existence is not a tested release. AU offers and BU-01/04 remain on hold.
- All 20 are internally specified offers, not 20 currently deliverable listings.

## Publication queue and next start point

1. Obtain human approval for marketplace account, KYC, payment, and posting
   activities; none is implied by this document.
2. Complete the DC manual native Google Sheets release check using synthetic
   data and save the evidence. The automated DC release checks have passed;
   AU still needs release verification, while BG and EC base products need
   package-level acceptance checks. Do not infer tier readiness from base files.
3. Review the local DC marketplace launch pack, confirm price and media, then
   obtain explicit approval before creating any external listing.
4. Build a factual inventory of blog-linked service channels, then add a
   separate mapping row for each. Do not infer a 20-channel total.

## Verification record

- Catalog arithmetic: 16 individual offers + 4 bundles = 20.
- Source review: DC and BG boundaries and EC listing were checked. EC is
  implemented; AU is a prototype. The readiness section supersedes older status.
- Channel evidence reviewed: 2026-08-29. External evidence supports listing
  mechanics only; it does not prove seller eligibility, KYC completion, payout
  availability, or publication approval.
