# FinFlow-Ledger — Cashflow Allocation & Forecasting Engine

**FinFlow-Ledger** is a lightweight, zero-dependency cashflow ledger, bucket allocation tracker, and multi-month liquidity forecasting engine built using the **Python 3 Standard Library** and JSON storage.

---

## Key Features

1. **Bucket-Based Cashflow Tracking (`needs`, `savings`, `growth`)**
   Records `INCOME`, `EXPENSE`, and `ALLOCATION` transactions with strict date, bucket, and positive-amount validation (`ledger_engine.py`).
2. **Allocation Rule Variance Analysis**
   Compares actual outflow distribution against customizable target percentages (default: `50% needs / 30% savings / 20% growth`).
3. **Multi-Period Cashflow Forecasting**
   Projects future liquidity balances across 1 to 60 months based on historical net cashflow velocity or custom monthly deltas.
4. **Downstream ERP Ledger Integration (`margin-pulse` -> `finflow-ledger`)**
   Acts as the downstream financial sink in the closed-loop ERP ecosystem, receiving idempotent working capital commitments (`ALLOCATION` -> `growth`) and positive net profit projections (`INCOME` -> `savings`) from `margin-pulse` (`--closed-loop`).

---

## Directory Structure

    finflow-ledger/
    ├── data/
    │   └── finflow_db.json     # Persistent JSON ledger & allocation rules
    ├── storage.py              # File I/O layer and default baseline seeding
    ├── ledger_engine.py        # Core validation, summary analytics, & forecasting engine
    ├── main.py                 # Interactive CLI interface
    └── test_ledger.py          # Automated unit test suite

---

## Usage

Run interactive CLI:

    python3 main.py

Run automated unit tests:

    python3 -m unittest test_ledger.py -v
