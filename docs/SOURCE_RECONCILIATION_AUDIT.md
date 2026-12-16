# Source Reconciliation Audit — Excel Dashboard Release

**Date:** 2026-12-16  
**Status:** Initial dashboard workbooks generated; source reconciliation NOT certified.

## Scope reviewed

Repository README files, model guides, runner scripts, selected model source files and stated dataset/output conventions were reviewed for:

- Financial_Modelling
- FPNA_Analytics
- Finance_Process_Analytics
- Corporate_Finance
- AI_Finance_Automation
- Infrastructure_Project_Finance

## Confirmed project inventory

| Source repository | Portfolio cases | Source-level notes |
|---|---:|---|
| Financial_Modelling | 12 | Sector-specific model scripts; central generator runs each model and collects financial statements, valuation/sensitivity or infrastructure scenario outputs. Education model integrates statements and DCF. |
| FPNA_Analytics | 7 | CSV-driven analysis modules; budget variance uses price/volume bridge; rolling forecast creates 18 months across three scenarios. |
| Finance_Process_Analytics | 7 | CSV + SQLite SQL pipeline; AR, AP, P2P, O2C, bank reconciliation, close and working capital. Process guide documents simplified controls and assumptions. |
| Corporate_Finance | 7 | M&A, LBO, capital allocation, Monte Carlo, valuation, restructuring and distress; three scenarios and synthetic INR million assumptions. |
| AI_Finance_Automation | 5 | Virtual CFO, MIS, transaction anomaly review, allowlisted natural-language analytics and invoice extraction; some modules have heuristic or unvalidated outputs. |
| Infrastructure_Project_Finance | 8 | Solar, hydro, EPC, real estate, airport, data centre, metro and telecom; three scenarios, sensitivity cases, project finance metrics. |

**Portfolio inventory total: 46 case dashboards.** This is the planned dashboard count, not a certification that every workbook is already source-reconciled.

## Material reconciliation requirements

1. Replace generic illustrative trend series in the initial Excel prototypes with source-generated outputs from each repository.
2. Preserve each repository's native units: Financial_Modelling education and most sectors use INR lakh; infrastructure BOT case uses INR crore; Corporate_Finance uses INR million; Infrastructure_Project_Finance methodology specifies INR million.
3. Retain source-specific periods, scenario labels, model names, and KPI definitions. Do not combine ratios, balances and flows as if they were additive.
4. Reconcile Excel calculations to source CSV outputs and test key identities, including balance sheet checks, cash flow bridges, DCF guardrails, debt schedules, DSCR/LLCR and scenario/sensitivity outputs where applicable.
5. Review known model limitations before presenting results as decision-ready. Examples include simplified working-capital and accounting treatments, heuristic CFO scoring, unvalidated anomaly flags, and project-finance assumptions explicitly excluded from bankable appraisal.
6. Run a spreadsheet calculation engine and compare cached Excel results with independently calculated source values. Structural formula checks alone are insufficient.

## Current workbook prototype QA

Six workbooks were generated with one project tab per listed case, a portfolio index, KPI cards, trend charts, scenario selector and hidden supporting sheets. They were recalculated in LibreOffice and checked for populated KPI formula results and chart presence.

These prototypes use generic synthetic placeholder series. They are **not yet reconciled to the source repositories** and must not be represented as certified outputs or investment/operating recommendations.

## Release decision

**Do not certify or publish the current prototype workbooks as source-reconciled deliverables.** The next release must be generated from the repositories' actual output CSVs or faithfully reproduced source formulas, followed by model-by-model numeric reconciliation and regression tests. The existing model repositories and source logic should remain unchanged unless a separately reviewed defect is found.


## Follow-on validation: Education model workbook

**Workbook:** `01_Education_Source_Reconciled.xlsx` (generated as a downloadable working artifact; not yet committed as a binary to this repository).

The Education case in `Financial_Modelling` was selected as the first source-specific implementation because its source assumptions, forecast engine, DCF logic and unit tests are available and clearly documented.

### Source mapping

- `Financial_Modelling/assumptions.py`: eight annual periods FY24–FY31 and operating/financial drivers; INR lakh.
- `Financial_Modelling/financial_model.py`: integrated P&L, balance sheet, cash flow and FCFF forecast; base, upside and downside scenarios.
- `Financial_Modelling/valuation.py`: FY26 year-end DCF and 5×5 WACC / terminal-growth sensitivity.
- `Financial_Modelling/main.py`: scenario loop and source CSV export definitions.
- `Financial_Modelling/test_model.py`: balance sheet, cash roll-forward, scenario ordering and DCF behaviour tests.

### Workbook contents

Eight sheets: Executive Dashboard, Base, Upside, Downside, Assumptions, DCF Valuation, Reconciliation and Read Me. The three scenario tabs reproduce the source model's eight annual periods and reported line items. DCF sensitivity uses the source grid (WACC 11%–15%; terminal growth 2%–6%).

### Validation performed

- Reproduced the Education model's published forecast logic and driver assumptions.
- Checked 24 balance-sheet identities across three scenarios and eight years: all passed within 1e-8.
- Checked 24 cash roll-forward identities across three scenarios and eight years: all passed within 1e-8.
- Confirmed the three scenario outputs, DCF outputs and all 25 sensitivity points are populated.
- FY31 revenue (INR lakh): Base 7,263.22; Upside 8,229.22; Downside 5,988.52.
- Base DCF enterprise value: INR 13,951.93 lakh; equity value: INR 14,825.57 lakh.

### Qualification

This is a source-logic-reproduced workbook, not an independently CSV-to-Excel reconciled release. The source repository's generated CSV outputs were not available in the reviewed file set for a direct row-by-row comparison. The workbook and this audit therefore do not claim independent CSV parity or investment-grade certification. The underlying model remains synthetic and retains the limitations documented in the source README.

### Next implementation sequence

Complete the remaining 11 Financial_Modelling sector cases using their native source outputs and unit conventions; then repeat the same source mapping, control checks and limitation review for FP&A, Finance Process, Corporate Finance, AI Finance Automation and Infrastructure Project Finance. Do not mark a workbook certified until source-output parity is demonstrated.
