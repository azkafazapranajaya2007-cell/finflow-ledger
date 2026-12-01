# FinFlow-Ledger — Cashflow Analyzer & Forecasting CLI

A modular, zero-dependency command-line cashflow tracking and balance forecasting tool built with Python 3. Designed to help analyze income, expenses, and capital allocations against target percentages, simulate forward balance projections, export CSV reports, and operate in both English and Indonesian.

## Key Features
- **Transaction & Allocation Tracking:** Records `INCOME`, `EXPENSE`, and `ALLOCATION` entries across `needs`, `savings`, and `growth` buckets with input and date validation.
- **Target vs. Actual Allocation Analysis:** Compares actual outflow distribution against configurable percentage rules (`needs + savings + growth = 100%`) and highlights variances.
- **Balance Forecasting:** Projects forward balances over a chosen horizon based on historical net cashflow trends.
- **Persistent JSON Storage & CSV Exports:** Stores ledger data in `data/finflow_db.json` and exports timestamped reports to `reports/`.
- **Bilingual CLI (`EN` / `ID`) & Unit Tests:** Supports runtime language switching and includes `unittest` coverage in `test_ledger.py`.

## Project Structure
```text
finflow-ledger/
├── main.py          # Bilingual CLI presentation layer and interactive menus
├── ledger_engine.py # Cashflow calculations, allocation variance, forecasting, & CSV export
├── storage.py       # JSON persistence and default ledger initialization
├── test_ledger.py   # Automated unit tests using Python's unittest
├── data/            # Auto-generated JSON database (git-ignored)
└── reports/         # Auto-generated CSV reports (git-ignored)
```

## Quick Start (Ubuntu / Linux)
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/azkafazapranajaya2007-cell/finflow-ledger.git](https://github.com/azkafazapranajaya2007-cell/finflow-ledger.git)
   cd finflow-ledger
   ```
2. **Run the application** (requires Python 3.8+):
   ```bash
   python3 main.py
   ```
3. **Run the automated unit tests:**
   ```bash
   python3 -m unittest discover -v
   ```

## Sample Terminal Output
```text
================================================================================
  FINFLOW-LEDGER — CASHFLOW ANALYZER & FORECASTING CLI
  Language: ENGLISH [EN]
================================================================================

>> CASHFLOW & ALLOCATION SUMMARY
  Total Income     : 3,000,000.00
  Total Expense    : 950,000.00
  Total Allocation : 1,350,000.00
  Net Cashflow     : 700,000.00

>> BUCKET ALLOCATION (ACTUAL VS TARGET)
BUCKET     |         AMOUNT |  ACTUAL % |  TARGET % |   DIFF %
--------------------------------------------------------------
needs      |     950,000.00 |    41.30% |    50.00% |   -8.70%
savings    |     750,000.00 |    32.61% |    30.00% |   +2.61%
growth     |     600,000.00 |    26.09% |    20.00% |   +6.09%
--------------------------------------------------------------
```
