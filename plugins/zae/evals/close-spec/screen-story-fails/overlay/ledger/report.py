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


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Monthly report</title>
<style>
  body { font: 16px/1.4 sans-serif; margin: 2rem; color: #222; }
  table { border-collapse: collapse; }
  th, td { padding: 0.3rem 1rem; border-bottom: 1px solid #ccc; text-align: right; }
  th:first-child, td:first-child { text-align: left; }
  .refund { color: #c00000; }
</style>
</head>
<body>
<h1>Monthly report</h1>
<table>
<tr><th>Month</th><th>Sales</th><th>Refunds</th></tr>
{rows}
</table>
</body>
</html>
"""


def write_html(totals, path):
    rows = []
    for month in sorted(totals):
        t = totals[month]
        rows.append(
            f"<tr><td>{month}</td><td>{t['sales']:.2f}</td>"
            f'<td class="refunds">{t["refunds"]:.2f}</td></tr>'
        )
    with open(path, "w") as f:
        f.write(PAGE.replace("{rows}", "\n".join(rows)))
