# Excel Finance Studio

**Shah Faisal | Finance & Analytics**

An evolving collection of Excel finance dashboards and model templates built with Python and openpyxl. The repository now contains a working five-year operating model workbook generator. The original 46-workbook catalogue remains a roadmap, not a completed deliverable.

## Current release: Operating Model Dashboard MVP

Generates `outputs/financial_dashboard_template.xlsx` with:

- **Inputs:** editable synthetic operating and valuation assumptions.
- **Forecast:** five-year revenue, gross profit, operating expenses, EBITDA, EBIT, simplified cash tax, NOPAT, capex, net working capital and FCFF.
- **Dashboard:** FY2031 headline metrics and an illustrative Gordon Growth enterprise value, with a discount-rate versus terminal-growth guardrail.
- A revenue and EBITDA trend chart.

All figures are illustrative INR values. The workbook contains formulas and recalculates when opened in Excel or a compatible spreadsheet application. Python validation checks workbook structure and key formula presence; it does not independently calculate Excel formula results.

## Run locally

Python 3.9+:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python workbook_builder.py
```

The generated workbook is written to `outputs/financial_dashboard_template.xlsx`.

## Validation

GitHub Actions installs dependencies, runs the regression tests, compiles Python files and generates the workbook. The tests validate workbook structure and formula wiring. A spreadsheet calculation engine is not currently part of CI, so formula output values should be reviewed in Excel before business use.

## Model boundaries

- Synthetic, annual and simplified operating assumptions.
- Cash taxes are modelled as a percentage of positive EBIT.
- Working capital is represented by a revenue ratio.
- No full balance sheet, debt schedule, monthly seasonality, scenario manager, or audited accounting integration is included in this MVP.
- The Gordon Growth value is illustrative and is not a transaction valuation or investment recommendation.

## Planned expansion

The 46-dashboard roadmap will be delivered in stages across financial modelling, FP&A, corporate finance, finance operations, AI analytics and infrastructure finance. Each workbook will be added only after its calculations, formula integrity and outputs have been tested.

## Source repositories

- [Financial_Modelling](https://github.com/faesalshah-cloud/Financial_Modelling)
- [FPNA_Analytics](https://github.com/faesalshah-cloud/FPNA_Analytics)
- [Finance_Process_Analytics](https://github.com/faesalshah-cloud/Finance_Process_Analytics)
- [Corporate_Finance](https://github.com/faesalshah-cloud/Corporate_Finance)
- [AI_Finance_Automation](https://github.com/faesalshah-cloud/AI_Finance_Automation)
- [Infrastructure_Project_Finance](https://github.com/faesalshah-cloud/Infrastructure_Project_Finance)

[Professional portfolio](https://faesalshah-cloud.github.io/)
