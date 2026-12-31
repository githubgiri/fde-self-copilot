"""Day 2 team-time task / AI Builder Sprint 1 "data profiling": check the client's baseline
against the historical ticket data (300 records in the Hatchtra synthetic data pack).

Usage:  python3 scripts/baseline_check.py data/tickets/tickets.csv
        (check the pack for the real file and column names, then edit COLS below)

What it tells you, and what it cannot:
  * break-type shares: compare with the client's 28/20/17/15/11/9 table
  * elapsed minutes (closed - opened): this is NOT handling effort, because it includes
    waiting for the counterparty. Use it as an upper bound; time a sample of 20 for effort.
  * escalation rate and share open after T+2, if the columns exist
Every number you confirm here moves from S (said) to M (measured) in the criteria sheet.
"""
import sys

import pandas as pd

COLS = {"type": "break_type", "opened": "opened_at", "closed": "closed_at",
        "escalated": "escalated", "aged": "open_after_t2", "effort": "effort_minutes_logged"}


def flag(series):
    """Y/N, yes/no, true/false or 1/0 -> bool (astype(bool) would make every non-empty string True)."""
    return series.astype(str).str.strip().str.upper().isin(["Y", "YES", "TRUE", "1"])

CLIENT = {"SSI mismatch": .28, "Missing or wrong allocation": .20, "Price or quantity mismatch": .17,
          "Unmatched confirmation": .15, "Insufficient securities": .11, "Corporate-action impact": .09}


def main(path):
    df = pd.read_csv(path)
    print("Columns:", df.columns.tolist())
    missing = [v for v in COLS.values() if v not in df.columns]
    if missing:
        print("Edit COLS: these columns are not in the file:", missing)
    if COLS["type"] in df:
        shares = df[COLS["type"]].value_counts(normalize=True).round(3)
        print("\nBreak-type share (measured vs client):")
        for t, s in shares.items():
            print(f"  {t:<32}{s:>7.1%}   client {CLIENT.get(t, float('nan')):.0%}")
    if COLS["opened"] in df and COLS["closed"] in df:
        mins = (pd.to_datetime(df[COLS["closed"]]) - pd.to_datetime(df[COLS["opened"]])).dt.total_seconds() / 60
        print(f"\nElapsed minutes: mean {mins.mean():.1f}, median {mins.median():.1f}, p90 {mins.quantile(.9):.1f}")
        print("  (elapsed includes waiting: the client's 22 min 'handling time' must be timed separately)")
        if COLS["type"] in df:
            print(df.assign(mins=mins).groupby(COLS["type"])["mins"].median().round(1).to_string())
    if COLS["effort"] in df:
        eff = pd.to_numeric(df[COLS["effort"]], errors="coerce")
        print(f"\nLogged effort minutes: mean {eff.mean():.1f}, median {eff.median():.1f}, "
              f"missing {eff.isna().sum()} of {len(df)} tickets")
        if COLS["type"] in df:
            g = df.assign(eff=eff).groupby(COLS["type"])["eff"]
            share = (g.sum() / eff.sum()).round(3)
            print(pd.DataFrame({"mean_min": g.mean().round(1), "share_of_effort": share}).to_string())
    for key in ("escalated", "aged"):
        if COLS[key] in df:
            print(f"\n{key}: {flag(df[COLS[key]]).mean():.1%}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
