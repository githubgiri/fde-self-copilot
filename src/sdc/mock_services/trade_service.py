"""Mock trade capture service (read-only). Wrapped as the `trade_lookup` MCP server in Sprint 2.

  PYTHONPATH=src python -m sdc.mock_services.trade_service --port 8081

  GET /health
  GET /trades/{trade_id}                    booked trade (SSI account masked)
  GET /trades?counterparty_id=CP-007&settle_date=2026-11-30   up to 50 trades
  GET /trades/{trade_id}/confirmation      counterparty confirmation (account masked)
  GET /trades/{trade_id}/allocations       block splits, ours vs counterparty
  GET /trades/{trade_id}/position          available custody position (sells only)
  GET /corporate-actions?isin=...          events on an ISIN
"""
from __future__ import annotations

import argparse

from sdc.mock_services.common import Router, load_csv, mask, serve

TRADES = {t["trade_id"]: t for t in load_csv("trades/trades.csv")}
CONFS = {c["our_trade_id"]: c for c in load_csv("trades/confirmations.csv")}
ALLOCS: dict = {}
for a in load_csv("trades/allocations.csv"):
    ALLOCS.setdefault(a["trade_id"], []).append(a)
POS = {p["trade_id"]: p for p in load_csv("trades/positions.csv")}
CAS = load_csv("trades/corporate_actions.csv")


def _masked(row, field):
    return {**row, field: mask(row[field])}


class TradeService(Router):
    ROUTES = [(r"/health", "health"), (r"/trades", "search"), (r"/trades/([\w-]+)", "trade"),
              (r"/trades/([\w-]+)/confirmation", "confirmation"), (r"/trades/([\w-]+)/allocations", "allocations"),
              (r"/trades/([\w-]+)/position", "position"), (r"/corporate-actions", "corporate_actions")]

    def health(self):
        return 200, {"status": "ok", "trades": len(TRADES)}

    def trade(self, tid):
        t = TRADES.get(tid)
        return (200, _masked(t, "ssi_account_on_file")) if t else (404, {"error": f"trade {tid} not found"})

    def search(self, counterparty_id=None, settle_date=None, **_):
        rows = [t for t in TRADES.values() if (not counterparty_id or t["counterparty_id"] == counterparty_id)
                and (not settle_date or t["settle_date"] == settle_date)]
        return 200, {"count": len(rows), "trades": [_masked(t, "ssi_account_on_file") for t in rows[:50]]}

    def confirmation(self, tid):
        c = CONFS.get(tid)
        return (200, _masked(c, "ssi_account")) if c else (404, {"error": f"no confirmation received for {tid}"})

    def allocations(self, tid):
        if tid not in TRADES:
            return 404, {"error": f"trade {tid} not found"}
        t = TRADES[tid]
        rows = ALLOCS.get(tid, [])
        return 200, {"trade_id": tid, "is_block": t["is_block"], "block_qty": t["block_qty"],
                     "our_sum": sum(int(a["our_qty"]) for a in rows), "allocations": rows}

    def position(self, tid):
        p = POS.get(tid)
        return (200, p) if p else (404, {"error": f"no position record for {tid} (buys have none)"})

    def corporate_actions(self, isin=None, **_):
        return 200, {"events": [e for e in CAS if not isin or e["isin"] == isin]}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8081)
    serve(TradeService, ap.parse_args().port)
