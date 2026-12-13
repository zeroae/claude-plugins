"""Settings from ledger.toml at the repo root."""
import tomllib
from pathlib import Path

DEFAULT_ACCOUNT_CURRENCY = "USD"


def account_currency(path="ledger.toml"):
    """The account currency: `account_currency` in ledger.toml, or USD."""
    try:
        with open(Path(path), "rb") as f:
            return tomllib.load(f).get("account_currency", DEFAULT_ACCOUNT_CURRENCY)
    except FileNotFoundError:
        return DEFAULT_ACCOUNT_CURRENCY
