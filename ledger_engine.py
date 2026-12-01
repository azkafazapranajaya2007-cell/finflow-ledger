import csv
import os
from datetime import datetime
from storage import load_ledger, save_ledger

REPORT_DIR = "reports"
VALID_TYPES = {"INCOME", "EXPENSE", "ALLOCATION"}
VALID_BUCKETS = {"needs", "savings", "growth"}


class LedgerException(Exception):
    """Custom exception for cashflow and forecasting errors."""
    pass


class FinFlowEngine:
    def __init__(self):
        self.db = load_ledger()
        self.rules = self.db.get("allocation_rules", {"needs": 50.0, "savings": 30.0, "growth": 20.0})
        self.transactions = self.db.get("transactions", [])

    def _sync(self):
        self.db["allocation_rules"] = self.rules
        self.db["transactions"] = self.transactions
        save_ledger(self.db)

    def _next_tx_id(self) -> str:
        if not self.transactions:
            return "TX-001"
        max_num = max(int(t["id"].split("-")[1]) for t in self.transactions)
        return f"TX-{max_num + 1:03d}"

    @staticmethod
    def _validate_date(date_str: str) -> str:
        cleaned = date_str.strip()
        try:
            datetime.strptime(cleaned, "%Y-%m-%d")
        except ValueError:
            raise LedgerException("INVALID_DATE")
        return cleaned

    def add_transaction(
        self,
        tx_type: str,
        bucket: str,
        category: str,
        amount: float,
        date_str: str = "",
        note: str = ""
    ) -> dict:
        t_type = tx_type.strip().upper()
        b_name = bucket.strip().lower()
        cat_clean = category.strip()

        if t_type not in VALID_TYPES:
            raise LedgerException("INVALID_TX_TYPE")
        if b_name not in VALID_BUCKETS:
            raise LedgerException("INVALID_BUCKET")
        if not cat_clean:
            raise LedgerException("EMPTY_CATEGORY")
        if amount <= 0:
            raise LedgerException("NON_POSITIVE_AMOUNT")

        tx_date = self._validate_date(date_str) if date_str.strip() else datetime.now().strftime("%Y-%m-%d")

        entry = {
            "id": self._next_tx_id(),
            "date": tx_date,
            "tx_type": t_type,
            "bucket": b_name,
            "category": cat_clean,
            "amount": float(amount),
            "note": note.strip() or "-"
        }
        self.transactions.append(entry)
        self._sync()
        return entry

    def update_allocation_rules(self, needs: float, savings: float, growth: float) -> dict:
        if needs < 0 or savings < 0 or growth < 0:
            raise LedgerException("NEGATIVE_RULE")
        total = round(needs + savings + growth, 2)
        if abs(total - 100.0) > 1e-6:
            raise LedgerException("RULES_NOT_100")

        self.rules = {
            "needs": float(needs),
            "savings": float(savings),
            "growth": float(growth)
        }
        self._sync()
        return self.rules

    def get_summary(self) -> dict:
        total_income = sum(t["amount"] for t in self.transactions if t["tx_type"] == "INCOME")
        total_expense = sum(t["amount"] for t in self.transactions if t["tx_type"] == "EXPENSE")
        total_allocation = sum(t["amount"] for t in self.transactions if t["tx_type"] == "ALLOCATION")

        # Net cashflow: income minus outflows (expenses + allocations)
        net_cashflow = total_income - (total_expense + total_allocation)

        bucket_totals = {"needs": 0.0, "savings": 0.0, "growth": 0.0}
        for t in self.transactions:
            if t["tx_type"] in ("EXPENSE", "ALLOCATION"):
                bucket_totals[t["bucket"]] += t["amount"]

        total_outflow = sum(bucket_totals.values())
        allocation_comparison = {}
        for b in ("needs", "savings", "growth"):
            actual_pct = (bucket_totals[b] / total_outflow * 100.0) if total_outflow > 0 else 0.0
            target_pct = self.rules.get(b, 0.0)
            allocation_comparison[b] = {
                "amount": bucket_totals[b],
                "actual_pct": round(actual_pct, 2),
                "target_pct": round(target_pct, 2),
                "variance_pct": round(actual_pct - target_pct, 2)
            }

        return {
            "transaction_count": len(self.transactions),
            "total_income": total_income,
            "total_expense": total_expense,
            "total_allocation": total_allocation,
            "net_cashflow": net_cashflow,
            "allocation_comparison": allocation_comparison
        }

    def forecast_balance(self, months: int = 3, monthly_net_delta: float = None) -> list:
        if months <= 0 or months > 60:
            raise LedgerException("INVALID_MONTHS")

        summary = self.get_summary()
        current_balance = summary["net_cashflow"]

        if monthly_net_delta is None:
            # Estimate monthly net trend from distinct YYYY-MM periods if available
            months_set = {t["date"][:7] for t in self.transactions}
            num_periods = max(len(months_set), 1)
            monthly_delta = current_balance / num_periods
        else:
            monthly_delta = float(monthly_net_delta)

        projections = []
        running_balance = current_balance
        for m in range(1, months + 1):
            running_balance += monthly_delta
            projections.append({
                "month_step": m,
                "projected_delta": round(monthly_delta, 2),
                "projected_balance": round(running_balance, 2)
            })

        return projections

    def export_transactions_csv(self, output_dir: str = REPORT_DIR) -> str:
        os.makedirs(output_dir, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(output_dir, f"cashflow_ledger_{stamp}.csv")

        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=["id", "date", "tx_type", "bucket", "category", "amount", "note"]
            )
            writer.writeheader()
            writer.writerows(self.transactions)

        return filepath
