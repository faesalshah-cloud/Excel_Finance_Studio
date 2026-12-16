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
