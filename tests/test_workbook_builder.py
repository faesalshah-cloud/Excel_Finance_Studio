import tempfile
import unittest
from pathlib import Path
from openpyxl import load_workbook

from workbook_builder import build_workbook, validate_workbook

class WorkbookBuilderTests(unittest.TestCase):
    def test_builds_three_sheet_formula_driven_workbook(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = build_workbook(Path(tmp) / "model.xlsx")
            self.assertTrue(path.exists())
            wb = load_workbook(path, data_only=False)
            self.assertEqual(wb.sheetnames, ["Inputs", "Forecast", "Dashboard"])
            self.assertTrue(str(wb["Forecast"]["B13"].value).startswith("="))
            self.assertTrue(str(wb["Dashboard"]["B6"].value).startswith("="))

    def test_validation_passes_for_default_assumptions(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = build_workbook(Path(tmp) / "model.xlsx")
            self.assertEqual(validate_workbook(path), [])

if __name__ == "__main__":
    unittest.main()
