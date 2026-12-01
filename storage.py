import json
import os

DATA_DIR = "data"
DB_FILE = os.path.join(DATA_DIR, "finflow_db.json")

DEFAULT_DB = {
    "allocation_rules": {
        "needs": 50.0,
        "savings": 30.0,
        "growth": 20.0
    },
    "transactions": [
        {
            "id": "TX-001",
            "date": "2026-11-01",
            "tx_type": "INCOME",
            "bucket": "growth",
            "category": "Monthly Stipend / Allowance",
            "amount": 3000000.0,
            "note": "Initial monthly inflow"
        },
        {
            "id": "TX-002",
            "date": "2026-11-03",
            "tx_type": "EXPENSE",
            "bucket": "needs",
            "category": "Transport & Meals",
            "amount": 950000.0,
            "note": "Commute and daily meals"
        },
        {
            "id": "TX-003",
            "date": "2026-11-05",
            "tx_type": "ALLOCATION",
            "bucket": "savings",
            "category": "Emergency Reserve",
            "amount": 750000.0,
            "note": "Monthly reserve allocation"
        },
        {
            "id": "TX-004",
            "date": "2026-11-06",
            "tx_type": "ALLOCATION",
            "bucket": "growth",
            "category": "Long-Term Index / Fund",
            "amount": 600000.0,
            "note": "Scheduled growth allocation"
        }
    ]
}


def load_ledger() -> dict:
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DB_FILE):
        save_ledger(DEFAULT_DB)
        return json.loads(json.dumps(DEFAULT_DB))

    with open(DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_ledger(data: dict) -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
