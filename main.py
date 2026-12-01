import os
import sys
from ledger_engine import FinFlowEngine, LedgerException

RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
DIM = "\033[2m"

TEXTS = {
    "EN": {
        "title": "FINFLOW-LEDGER — CASHFLOW ANALYZER & FORECASTING CLI",
        "lang": "Language: ENGLISH [EN]",
        "menu": [
            "1. View All Transactions",
            "2. Record New Transaction (INCOME / EXPENSE / ALLOCATION)",
            "3. View Cashflow Summary & Allocation Targets",
            "4. Update Allocation Rules (Needs / Savings / Growth = 100%)",
            "5. Run Balance Forecast",
            "6. Export Ledger to CSV",
            "7. Switch Language (EN <-> ID)",
            "0. Exit"
        ],
        "choose": "Select option: ",
        "prompt_type": "Type (INCOME / EXPENSE / ALLOCATION): ",
        "prompt_bucket": "Bucket (needs / savings / growth): ",
        "prompt_cat": "Category: ",
        "prompt_amt": "Amount: ",
        "prompt_date": "Date [YYYY-MM-DD, blank = today]: ",
        "prompt_note": "Note (optional): ",
        "prompt_needs": "Target Needs %: ",
        "prompt_savings": "Target Savings %: ",
        "prompt_growth": "Target Growth %: ",
        "prompt_months": "Forecast horizon (months, 1-60): ",
        "succ_tx": "Transaction recorded:",
        "succ_rules": "Allocation rules updated successfully.",
        "succ_export": "Ledger exported to:",
        "sum_hdr": "CASHFLOW & ALLOCATION SUMMARY",
        "alloc_hdr": "BUCKET ALLOCATION (ACTUAL VS TARGET)",
        "fc_hdr": "BALANCE PROJECTION",
        "err_num": "Input Error: Please enter a valid number.",
        "err_INVALID_TX_TYPE": "Validation Error: Type must be INCOME, EXPENSE, or ALLOCATION.",
        "err_INVALID_BUCKET": "Validation Error: Bucket must be needs, savings, or growth.",
        "err_EMPTY_CATEGORY": "Validation Error: Category cannot be empty.",
        "err_NON_POSITIVE_AMOUNT": "Validation Error: Amount must be greater than 0.",
        "err_INVALID_DATE": "Validation Error: Use YYYY-MM-DD format.",
        "err_NEGATIVE_RULE": "Validation Error: Percentages cannot be negative.",
        "err_RULES_NOT_100": "Validation Error: Needs + Savings + Growth must equal 100%.",
        "err_INVALID_MONTHS": "Validation Error: Months must be between 1 and 60.",
        "invalid": "Invalid menu selection.",
        "pause": "\nPress [Enter] to continue...",
        "bye": "Exiting FinFlow-Ledger. Stay disciplined!"
    },
    "ID": {
        "title": "FINFLOW-LEDGER — ANALISIS ARUS KAS & PROYEKSI SALDO",
        "lang": "Bahasa: INDONESIA [ID]",
        "menu": [
            "1. Lihat Semua Transaksi",
            "2. Catat Transaksi Baru (INCOME / EXPENSE / ALLOCATION)",
            "3. Lihat Ringkasan Arus Kas & Target Alokasi",
            "4. Atur Persentase Alokasi (Needs / Savings / Growth = 100%)",
            "5. Jalankan Proyeksi Saldo Bulanan",
            "6. Ekspor Buku Kas ke CSV",
            "7. Ganti Bahasa / Switch Language (ID <-> EN)",
            "0. Keluar"
        ],
        "choose": "Pilih menu: ",
        "prompt_type": "Tipe (INCOME / EXPENSE / ALLOCATION): ",
        "prompt_bucket": "Pos/Bucket (needs / savings / growth): ",
        "prompt_cat": "Kategori: ",
        "prompt_amt": "Nominal: ",
        "prompt_date": "Tanggal [YYYY-MM-DD, kosong = hari ini]: ",
        "prompt_note": "Catatan (opsional): ",
        "prompt_needs": "Target Needs %: ",
        "prompt_savings": "Target Savings %: ",
        "prompt_growth": "Target Growth %: ",
        "prompt_months": "Durasi proyeksi (bulan, 1-60): ",
        "succ_tx": "Transaksi tercatat:",
        "succ_rules": "Aturan alokasi berhasil diperbarui.",
        "succ_export": "Buku kas berhasil diekspor ke:",
        "sum_hdr": "RINGKASAN ARUS KAS & ALOKASI",
        "alloc_hdr": "PERBANDINGAN POS ALOKASI (AKTUAL VS TARGET)",
        "fc_hdr": "PROYEKSI SALDO",
        "err_num": "Error Input: Masukkan angka yang valid.",
        "err_INVALID_TX_TYPE": "Error Validasi: Tipe harus INCOME, EXPENSE, atau ALLOCATION.",
        "err_INVALID_BUCKET": "Error Validasi: Bucket harus needs, savings, atau growth.",
        "err_EMPTY_CATEGORY": "Error Validasi: Kategori wajib diisi.",
        "err_NON_POSITIVE_AMOUNT": "Error Validasi: Nominal harus lebih dari 0.",
        "err_INVALID_DATE": "Error Validasi: Gunakan format YYYY-MM-DD.",
        "err_NEGATIVE_RULE": "Error Validasi: Persentase tidak boleh negatif.",
        "err_RULES_NOT_100": "Error Validasi: Total Needs + Savings + Growth harus 100%.",
        "err_INVALID_MONTHS": "Error Validasi: Jumlah bulan harus antara 1 sampai 60.",
        "invalid": "Pilihan menu tidak valid.",
        "pause": "\nTekan [Enter] untuk melanjutkan...",
        "bye": "Keluar dari FinFlow-Ledger. Tetap konsisten!"
    }
}


class FinFlowCLI:
    def __init__(self):
        self.engine = FinFlowEngine()
        self.lang = "EN"

    def t(self, key: str):
        return TEXTS[self.lang][key]

    def clear(self):
        os.system("cls" if os.name == "nt" else "clear")

    def pause(self):
        input(f"{DIM}{self.t('pause')}{RESET}")

    def header(self):
        self.clear()
        print(f"{CYAN}{BOLD}{'=' * 80}{RESET}")
        print(f"{CYAN}{BOLD}  {self.t('title')}{RESET}")
        print(f"{YELLOW}  {self.t('lang')}{RESET}")
        print(f"{CYAN}{BOLD}{'=' * 80}{RESET}\n")

    def render_transactions(self):
        txs = self.engine.transactions
        print(f"{BOLD}{'ID':<7} | {'DATE':<10} | {'TYPE':<10} | {'BUCKET':<8} | {'CATEGORY':<24} | {'AMOUNT':>14}{RESET}")
        print("-" * 82)
        for t in txs:
            cat = (t["category"][:21] + "...") if len(t["category"]) > 24 else t["category"]
            color = GREEN if t["tx_type"] == "INCOME" else (CYAN if t["tx_type"] == "ALLOCATION" else YELLOW)
            print(
                f"{t['id']:<7} | {t['date']:<10} | {color}{t['tx_type']:<10}{RESET} | "
                f"{t['bucket']:<8} | {cat:<24} | {t['amount']:>14,.2f}"
            )
        print("-" * 82)

    def render_summary(self):
        s = self.engine.get_summary()
        net_color = GREEN if s["net_cashflow"] >= 0 else RED
        print(f"{GREEN}{BOLD}>> {self.t('sum_hdr')}{RESET}")
        print(f"  Total Income     : {GREEN}{s['total_income']:,.2f}{RESET}")
        print(f"  Total Expense    : {YELLOW}{s['total_expense']:,.2f}{RESET}")
        print(f"  Total Allocation : {CYAN}{s['total_allocation']:,.2f}{RESET}")
        print(f"  Net Cashflow     : {net_color}{BOLD}{s['net_cashflow']:,.2f}{RESET}")

        print(f"\n{CYAN}{BOLD}>> {self.t('alloc_hdr')}{RESET}")
        print(f"{BOLD}{'BUCKET':<10} | {'AMOUNT':>14} | {'ACTUAL %':>9} | {'TARGET %':>9} | {'DIFF %':>8}{RESET}")
        print("-" * 62)
        for b, info in s["allocation_comparison"].items():
            diff_color = GREEN if abs(info["variance_pct"]) <= 5.0 else YELLOW
            print(
                f"{b:<10} | {info['amount']:>14,.2f} | {info['actual_pct']:>8.2f}% | "
                f"{info['target_pct']:>8.2f}% | {diff_color}{info['variance_pct']:>+7.2f}%{RESET}"
            )
        print("-" * 62)

    def run(self):
        while True:
            self.header()
            for item in self.t("menu"):
                print(f"  {item}")
            choice = input(f"\n{BOLD}{self.t('choose')}{RESET}").strip()

            try:
                if choice == "1":
                    self.header()
                    self.render_transactions()
                    self.pause()

                elif choice == "2":
                    self.header()
                    tx_type = input(self.t("prompt_type"))
                    bucket = input(self.t("prompt_bucket"))
                    cat = input(self.t("prompt_cat"))
                    amt = float(input(self.t("prompt_amt")))
                    dt = input(self.t("prompt_date"))
                    note = input(self.t("prompt_note"))
                    rec = self.engine.add_transaction(tx_type, bucket, cat, amt, dt, note)
                    print(f"\n{GREEN}{self.t('succ_tx')} [{rec['id']}] {rec['amount']:,.2f}{RESET}")
                    self.pause()

                elif choice == "3":
                    self.header()
                    self.render_summary()
                    self.pause()

                elif choice == "4":
                    self.header()
                    n = float(input(self.t("prompt_needs")))
                    s = float(input(self.t("prompt_savings")))
                    g = float(input(self.t("prompt_growth")))
                    self.engine.update_allocation_rules(n, s, g)
                    print(f"\n{GREEN}{self.t('succ_rules')}{RESET}")
                    self.pause()

                elif choice == "5":
                    self.header()
                    m = int(input(self.t("prompt_months")))
                    rows = self.engine.forecast_balance(months=m)
                    print(f"\n{GREEN}{BOLD}>> {self.t('fc_hdr')}{RESET}")
                    print(f"{BOLD}{'MONTH':<8} | {'MONTHLY DELTA':>16} | {'PROJECTED BALANCE':>18}{RESET}")
                    print("-" * 50)
                    for r in rows:
                        bal_color = GREEN if r["projected_balance"] >= 0 else RED
                        print(
                            f"+{r['month_step']:<7} | {r['projected_delta']:>+16,.2f} | "
                            f"{bal_color}{r['projected_balance']:>18,.2f}{RESET}"
                        )
                    print("-" * 50)
                    self.pause()

                elif choice == "6":
                    out = self.engine.export_transactions_csv()
                    print(f"\n{GREEN}{self.t('succ_export')} {CYAN}{out}{RESET}")
                    self.pause()

                elif choice == "7":
                    self.lang = "ID" if self.lang == "EN" else "EN"

                elif choice == "0":
                    print(f"\n{GREEN}{self.t('bye')}{RESET}")
                    sys.exit(0)

                else:
                    print(f"{RED}{self.t('invalid')}{RESET}")
                    self.pause()

            except ValueError:
                print(f"\n{RED}{self.t('err_num')}{RESET}")
                self.pause()
            except LedgerException as exc:
                print(f"\n{RED}{self.t(f'err_{exc}')}{RESET}")
                self.pause()


if __name__ == "__main__":
    FinFlowCLI().run()

