import os
import tempfile
import unittest
import storage
from ledger_engine import FinFlowEngine, LedgerException


class TestFinFlowEngine(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.orig_dir = storage.DATA_DIR
        self.orig_file = storage.DB_FILE

        storage.DATA_DIR = self.temp_dir.name
        storage.DB_FILE = os.path.join(self.temp_dir.name, "test_finflow.json")
        self.engine = FinFlowEngine()

    def tearDown(self):
        storage.DATA_DIR = self.orig_dir
        storage.DB_FILE = self.orig_file
        self.temp_dir.cleanup()

    def test_add_transaction_and_summary(self):
        self.engine.add_transaction("INCOME", "growth", "Side Project", 1000000, "2026-11-10", "Freelance")
        summary = self.engine.get_summary()
        self.assertEqual(summary["total_income"], 4000000.0)
        self.assertEqual(summary["net_cashflow"], 1700000.0)

    def test_rules_validation_and_forecast(self):
        with self.assertRaises(LedgerException) as ctx_err:
            self.engine.update_allocation_rules(60, 30, 20)
        self.assertEqual(str(ctx_err.exception), "RULES_NOT_100")

        updated = self.engine.update_allocation_rules(50, 25, 25)
        self.assertEqual(updated["savings"], 25.0)

        forecast = self.engine.forecast_balance(months=3)
        self.assertEqual(len(forecast), 3)

    def test_export_csv(self):
        out_csv = self.engine.export_transactions_csv(output_dir=self.temp_dir.name)
        self.assertTrue(os.path.exists(out_csv))


if __name__ == "__main__":
    unittest.main(verbosity=2)
