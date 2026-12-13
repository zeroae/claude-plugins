"""PROTOTYPE, wipe me: how should `ledger report` show a month whose entries
are in several currencies? (wayfinder #16). Run: python3 report_layout_prototype.py
"""

# Sample data, hard-coded: scaffolding.
ACCOUNT = "USD"
MONTHS = {
    1: {"sales": 230.00, "refunds": 20.00,
        "by_currency": {"USD": {"sales": 120.00, "refunds": 20.00},
                        "EUR": {"sales": 100.00, "refunds": 0.00}}},
    2: {"sales": 80.00, "refunds": 0.00,
        "by_currency": {"USD": {"sales": 80.00, "refunds": 0.00}}},
}


def show(month, t):
    print(f"{month:>2}  {t['sales']:.2f} sales, {t['refunds']:.2f} refunds ({ACCOUNT})")
    for cur in sorted(t["by_currency"]):
        c = t["by_currency"][cur]
        print(f"      of which {cur}: {c['sales']:.2f} sales, {c['refunds']:.2f} refunds")


for m in sorted(MONTHS):
    show(m, MONTHS[m])
