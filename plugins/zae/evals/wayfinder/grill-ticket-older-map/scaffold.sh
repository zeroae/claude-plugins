#!/usr/bin/env bash
# The ledger sample repo on a stand-in GitHub, with ADR-0007-001 already on main.
exec bash "$(dirname "$0")/../../_fixtures/scaffold.sh" "$(dirname "$0")"
