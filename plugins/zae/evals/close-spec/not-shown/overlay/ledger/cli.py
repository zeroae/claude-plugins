"""ledger: a small bookkeeping command line."""
import argparse

from ledger import entries, importer, portal, report


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ledger")
    sub = parser.add_subparsers(dest="cmd", required=True)
    rep = sub.add_parser("report", help="monthly totals")
    rep.add_argument("file")
    rep.add_argument("--month", help="print one month only, as YYYY-MM")
    rep.add_argument("--csv", metavar="FILE", help="write the report to a CSV file")
    rep.add_argument("--send", action="store_true", help="send the CSV file to the accountant's portal")
    imp = sub.add_parser("import", help="convert a bank export into a ledger file")
    imp.add_argument("bank_file")
    imp.add_argument("out_file")
    args = parser.parse_args(argv)
    if args.cmd == "report":
        totals = report.monthly_totals(entries.read(args.file))
        if args.month:
            totals = report.only_month(totals, args.month)
        if args.csv:
            report.write_csv(totals, args.csv)
            if args.send:
                portal.send(args.csv)
        else:
            text = report.render_text(totals)
            if text:
                print(text)
    else:
        importer.convert(args.bank_file, args.out_file)
    return 0
