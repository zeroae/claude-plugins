"""Monthly totals for `ledger report`."""
import csv


def monthly_totals(entries):
    """Sum sales and refunds per month of each year, keyed YYYY-MM."""
    totals = {}
    for e in entries:
        month = f"{e.day:%Y-%m}"
        t = totals.setdefault(month, {"sales": 0.0, "refunds": 0.0})
        t["sales" if e.kind == "sale" else "refunds"] += e.amount
    return totals


def only_month(totals, month):
    return {m: t for m, t in totals.items() if m == month}


def render_text(totals):
    lines = []
    for month in sorted(totals):
        t = totals[month]
        lines.append(f"{month}  sales {t['sales']:>10.2f}  refunds {t['refunds']:>10.2f}")
    return "\n".join(lines)


def write_csv(totals, path):
    with open(path, "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["month", "sales", "refunds"])
        for month in sorted(totals):
            t = totals[month]
            out.writerow([month, f"{t['sales']:.2f}", f"{t['refunds']:.2f}"])
