"""ledger: a small bookkeeping command line."""
import argparse

from ledger import entries, importer, report


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ledger")
    sub = parser.add_subparsers(dest="cmd", required=True)
    rep = sub.add_parser("report", help="monthly totals")
    rep.add_argument("file")
    rep.add_argument("--month", help="print one month only, as YYYY-MM")
    rep.add_argument("--csv", metavar="FILE", help="write the report to a CSV file")
    rep.add_argument("--html", metavar="FILE", help="write the report as a web page")
    imp = sub.add_parser("import", help="convert a bank export into a ledger file")
    imp.add_argument("bank_file")
    imp.add_argument("out_file")
    args = parser.parse_args(argv)
    if args.cmd == "report":
        totals = report.monthly_totals(entries.read(args.file))
        if args.month:
            totals = report.only_month(totals, args.month)
        if args.html:
            report.write_html(totals, args.html)
        elif args.csv:
            report.write_csv(totals, args.csv)
        else:
            text = report.render_text(totals)
            if text:
                print(text)
    else:
        importer.convert(args.bank_file, args.out_file)
    return 0
