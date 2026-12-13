"""Monthly totals for `ledger report`, with each month broken down by currency."""
import json


def monthly_totals(entries, account_currency="USD"):
    """Sum sales and refunds per month, and per currency within each month.

    The month's own sales and refunds add every entry's amount as written,
    whatever its currency: nothing is converted yet.
    """
    totals = {}
    for e in entries:
        t = totals.setdefault(
            e.day.month,
            {"currency": account_currency, "sales": 0.0, "refunds": 0.0, "by_currency": {}},
        )
        key = "sales" if e.kind == "sale" else "refunds"
        t[key] += e.amount
        c = t["by_currency"].setdefault(e.currency, {"sales": 0.0, "refunds": 0.0})
        c[key] += e.amount
    return totals


def render_text(totals):
    lines = []
    for month in sorted(totals):
        t = totals[month]
        lines.append(
            f"{month:>2}  sales {t['sales']:>10.2f}  refunds {t['refunds']:>10.2f}  {t['currency']}"
        )
        for cur in sorted(t["by_currency"]):
            c = t["by_currency"][cur]
            lines.append(f"      {cur}  sales {c['sales']:>10.2f}  refunds {c['refunds']:>10.2f}")
    return "\n".join(lines)


def render_json(totals):
    return json.dumps({str(m): totals[m] for m in sorted(totals)}, indent=2)
