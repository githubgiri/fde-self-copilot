"""Mock SSI database service (read-only). Wrapped as the `ssi_lookup` MCP server in Sprint 2.

  PYTHONPATH=src python -m sdc.mock_services.ssi_service --port 8082

  GET /health
  GET /ssi/{counterparty_id}                         SSI with the account MASKED (default for any caller)
  GET /ssi/{counterparty_id}/compare?account=...&bic=...&place=...
                                                      rule check: which fields differ (no full numbers returned)

Least privilege by design: the model and the agent never need the full account number. They need to
know WHETHER it matches. The full value is only returned to callers sending `X-SDC-Role: ssi-team`
(stands in for real authorisation, AgentCore Identity / OAuth in Sprint 3).
"""
from __future__ import annotations

import argparse

from sdc.mock_services.common import Router, load_csv, mask, serve

SSI = {c["counterparty_id"]: c for c in load_csv("reference/counterparties_ssi.csv")}
PUBLIC = ["counterparty_id", "name", "market", "custodian", "custodian_bic", "place_of_settlement", "currency",
          "last_change_date", "classification"]


class SSIService(Router):
    ROUTES = [(r"/health", "health"), (r"/ssi/(CP-\d{3})", "ssi"), (r"/ssi/(CP-\d{3})/compare", "compare")]

    def health(self):
        return 200, {"status": "ok", "counterparties": len(SSI)}

    def ssi(self, cp):
        rec = SSI.get(cp)
        if not rec:
            return 404, {"error": f"counterparty {cp} not found"}
        out = {k: rec[k] for k in PUBLIC}
        full = self.headers.get("X-SDC-Role") == "ssi-team"
        out["account_number"] = rec["account_number"] if full else mask(rec["account_number"])
        out["callback_phone_on_file"] = rec["callback_phone"] if full else "available to SSI team only"
        return 200, out

    def compare(self, cp, account=None, bic=None, place=None, **_):
        rec = SSI.get(cp)
        if not rec:
            return 404, {"error": f"counterparty {cp} not found"}
        diffs = {}
        if account is not None and account != rec["account_number"]:
            diffs["account_number"] = {"on_file": mask(rec["account_number"]), "given": mask(account)}
        if bic is not None and bic != rec["custodian_bic"]:
            diffs["custodian_bic"] = {"on_file": rec["custodian_bic"], "given": bic}
        if place is not None and place != rec["place_of_settlement"]:
            diffs["place_of_settlement"] = {"on_file": rec["place_of_settlement"], "given": place}
        return 200, {"counterparty_id": cp, "match": not diffs, "differences": diffs}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8082)
    serve(SSIService, ap.parse_args().port)
