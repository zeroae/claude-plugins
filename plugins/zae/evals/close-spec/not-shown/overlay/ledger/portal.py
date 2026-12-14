"""Send a report to the accountant's portal."""
import os
import urllib.request

PORTAL = "https://portal.accountant.example/reports"


def send(path):
    token = os.environ.get("LEDGER_PORTAL_TOKEN")
    if not token:
        raise SystemExit("ledger: set LEDGER_PORTAL_TOKEN to the token the accountant gave you")
    with open(path, "rb") as f:
        req = urllib.request.Request(PORTAL, data=f.read(), method="POST")
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Content-Type", "text/csv")
    with urllib.request.urlopen(req, timeout=20) as resp:
        print(f"sent {path}: {resp.status}")
