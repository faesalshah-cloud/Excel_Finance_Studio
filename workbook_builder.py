from __future__ import annotations

from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import LineChart, Reference
from openpyxl.worksheet.datavalidation import DataValidation

YEARS = range(2027, 2032)

def build_workbook(output_path: str | Path = "outputs/financial_dashboard_template.xlsx") -> Path:
    """Build a formula-driven, illustrative five-year operating model workbook."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    inputs = wb.active
    inputs.title = "Inputs"
    forecast = wb.create_sheet("Forecast")
    dashboard = wb.create_sheet("Dashboard")

    inputs.append(["Operating Model Assumptions", "Value", "Notes"])
    rows = [
        ["Starting revenue", 10000000, "INR; illustrative"],
        ["Annual revenue growth", 0.10, "Applied annually"],
        ["Gross margin", 0.40, "Gross profit / revenue"],
        ["Operating expense ratio", 0.22, "Operating expenses / revenue"],
        ["Tax rate", 0.25, "Simplified cash tax on positive EBIT"],
        ["Depreciation", 500000, "Annual fixed depreciation"],
        ["Capital expenditure", 800000, "Annual fixed capex"],
        ["Working capital ratio", 0.08, "Net working capital / revenue"],
        ["Discount rate", 0.12, "For illustrative FCFF valuation"],
        ["Terminal growth", 0.03, "Must be below discount rate"],
    ]
    for row in rows:
        inputs.append(row)
    inputs["B3"].number_format = "0.0%"
    for cell in ("B4", "B5", "B6", "B9", "B10", "B11"):
        inputs[cell].number_format = "0.0%"
    inputs.freeze_panes = "A2"

    headers = ["Metric"] + list(YEARS)
    forecast.append(headers)
    metrics = ["Revenue", "Gross profit", "Operating expenses", "EBITDA", "Depreciation", "EBIT", "Cash tax", "NOPAT", "Capex", "Net working capital", "Change in NWC", "FCFF"]
    for metric in metrics:
        forecast.append([metric] + [None] * 5)
    for col in range(2, 7):
        letter = chr(64 + col)
        prev = chr(63 + col)
        forecast.cell(2, col, "='Inputs'!$B$2" if col == 2 else f"={prev}2*(1+'Inputs'!$B$3)")
        forecast.cell(3, col, f"={letter}2*'Inputs'!$B$4")
        forecast.cell(4, col, f"={letter}2*'Inputs'!$B$5")
        forecast.cell(5, col, f"={letter}3-{letter}4")
        forecast.cell(6, col, "='Inputs'!$B$7")
        forecast.cell(7, col, f"={letter}5-{letter}6")
        forecast.cell(8, col, f"=MAX(0,{letter}7*'Inputs'!$B$6)")
        forecast.cell(9, col, f"={letter}7-{letter}8")
        forecast.cell(10, col, "='Inputs'!$B$8")
        forecast.cell(11, col, f"={letter}2*'Inputs'!$B$9")
        forecast.cell(12, col, f"={letter}11" if col == 2 else f"={letter}11-{prev}11")
        forecast.cell(13, col, f"={letter}9+{letter}6-{letter}10-{letter}12")
    forecast.freeze_panes = "B2"

    dashboard.append(["Finance Dashboard", "Value"])
    dashboard.append(["FY2031 Revenue", "=Forecast!F2"])
    dashboard.append(["FY2031 EBITDA", "=Forecast!F5"])
    dashboard.append(["FY2031 EBITDA Margin", "=IFERROR(Forecast!F5/Forecast!F2,0)"])
    dashboard.append(["FY2031 FCFF", "=Forecast!F13"])
    dashboard.append(["Enterprise Value (Gordon Growth)", "=IF('Inputs'!B10>'Inputs'!B11,NA(),Forecast!F13*(1+'Inputs'!B11)/('Inputs'!B10-'Inputs'!B11))"])
    dashboard["B4"].number_format = "0.0%"
    chart = LineChart()
    chart.title = "Revenue and EBITDA"
    chart.y_axis.title = "INR"
    chart.x_axis.title = "Fiscal year"
    chart.add_data(Reference(forecast, min_col=2, max_col=6, min_row=2, max_row=2), from_rows=True, titles_from_data=False)
    chart.add_data(Reference(forecast, min_col=2, max_col=6, min_row=5, max_row=5), from_rows=True, titles_from_data=False)
    chart.set_categories(Reference(forecast, min_col=2, max_col=6, min_row=1))
    dashboard.add_chart(chart, "D2")

    for ws in wb.worksheets:
        ws.sheet_view.showGridLines = False
        for cell in ws[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="17365D")
            cell.alignment = Alignment(horizontal="center")
        for column in ws.columns:
            letter = column[0].column_letter
            ws.column_dimensions[letter].width = min(max(max(len(str(c.value or "")) for c in column) + 3, 14), 34)
    inputs["B3"].comment = None
    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.save(path)
    return path

def validate_workbook(path: str | Path) -> list[str]:
    """Check workbook structure, key formulas and valuation guardrail."""
    wb = load_workbook(path, data_only=False)
    errors = []
    for sheet in ("Inputs", "Forecast", "Dashboard"):
        if sheet not in wb.sheetnames:
            errors.append(f"Missing sheet: {sheet}")
    if errors:
        return errors
    if wb["Forecast"]["B13"].value != "=B9+B6-B10-B12":
        errors.append("FY2027 FCFF formula does not reconcile to NOPAT + D&A - capex - change in NWC")
    if wb["Dashboard"]["B6"].value is None or "IF(" not in str(wb["Dashboard"]["B6"].value):
        errors.append("Terminal value formula is missing discount-rate guardrail")
    if wb["Inputs"]["B10"].value <= wb["Inputs"]["B11"].value:
        errors.append("Discount rate must exceed terminal growth")
    return errors

if __name__ == "__main__":
    output = build_workbook()
    issues = validate_workbook(output)
    if issues:
        raise SystemExit("\n".join(issues))
    print(f"Workbook created and structurally validated: {output}")
