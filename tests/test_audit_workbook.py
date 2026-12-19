import tempfile
import unittest
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from tools.audit_workbook import audit, inspect


class WorkbookAuditTest(unittest.TestCase):
    def test_counts_missing_and_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "example.xlsx"
            workbook = Workbook()
            ws = workbook.active
            ws.title = "Transactions"
            ws.append(["TransactionID", "UserID", "Amount", "Status", "Date"])
            ws.append(["t1", "u1", 100, "Successful", date(2026, 1, 1)])
            ws.append(["t2", "u1", 50, "Failed", date(2026, 1, 2)])
            ws.append(["t2", "u2", -10, "Successfull", "not-a-date"])
            ws.append([None, None, "invalid", None, None])
            workbook.save(path)
            self.assertEqual(inspect(path)[0]["header"][0], "TransactionID")
            result = audit(path, "Transactions", "TransactionID", "UserID", "Amount", "Status", "Date")
            self.assertEqual(result["nonempty_rows"], 4)
            self.assertEqual(result["distinct_nonblank_transaction_ids"], 2)
            self.assertEqual(result["duplicate_transaction_id_rows"], 1)
            self.assertEqual(result["distinct_nonblank_user_ids"], 2)
            self.assertEqual(result["successful_row_rate"], 0.5)
            self.assertEqual(result["sum_valid_amounts_all_statuses"], "140")
            self.assertEqual(result["invalid_amount_rows"], 1)
            self.assertEqual(result["negative_amount_rows"], 1)
            self.assertEqual(result["invalid_date_rows"], 1)
            self.assertEqual(result["monthly_row_counts"], {"2026-01": 2})
            self.assertEqual(result["missing_fields"]["status"], 1)
            with self.assertRaises(ValueError):
                audit(path, "Transactions", "missing", "UserID", "Amount", "Status", "Date")


if __name__ == "__main__":
    unittest.main()
