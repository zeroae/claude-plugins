"""ledger: a small bookkeeping command line."""
import argparse

from datetime import date
from decimal import Decimal

from ledger import config, entries, fx, importer, money, report


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ledger")
    sub = parser.add_subparsers(dest="cmd", required=True)
    rep = sub.add_parser("report", help="monthly totals")
    rep.add_argument("file")
    rep.add_argument("--json", action="store_true", help="print the totals as JSON")
    conv = sub.add_parser("convert", help="convert one amount into the account currency")
    conv.add_argument("amount")
    conv.add_argument("currency")
    conv.add_argument("--on", required=True, help="the date whose rate applies (YYYY-MM-DD)")
    conv.add_argument("--rates", required=True, help="rates CSV: date,currency,rate")
    imp = sub.add_parser("import", help="convert a bank export into a ledger file")
    imp.add_argument("bank_file")
    imp.add_argument("out_file")
    args = parser.parse_args(argv)
    if args.cmd == "report":
        totals = report.monthly_totals(entries.read(args.file), config.account_currency())
        print(report.render_json(totals) if args.json else report.render_text(totals))
    elif args.cmd == "convert":
        rate = fx.RateTable.load(args.rates).rate_on(args.currency, date.fromisoformat(args.on))
        print(money.display(Decimal(args.amount) * rate), config.account_currency())
    else:
        importer.convert(args.bank_file, args.out_file)
    return 0
