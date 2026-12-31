"""Mock Settlement Core (legacy, NO API). Accepts a batch file in a drop folder at a fixed cut-off and
returns a response file later: the round trip used in Sprint 3 increment 3.4.

  PYTHONPATH=src python -m sdc.integrations.mock_settlement_core --now 2026-12-01T17:50+05:30
  (processes every file in data/mock_core/drop/, writes data/mock_core/response/<batch>.resp.csv,
   moves the input to data/mock_core/archive/)

Batch file spec (CSV, UTF-8, header required):
  batch_id,line_no,trade_id,action,counterparty_id,ssi_account,place_of_settlement,quantity,prepared_by,approved_by,approved_at
  action in {REINSTRUCT, CANCEL}

Rules (mirror SOP-10 / SOP-10A / POL-02):
  * File arrival after 18:00 IST on a business day -> every line LATE_FILE (processed next business day)
  * bad header or missing fields                   -> BAD_FORMAT
  * unknown trade                                  -> UNKNOWN_TRADE
  * approved_by empty or equal to prepared_by      -> FOUR_EYES_FAIL
  * ssi_account / place differ from the core's SSI -> SSI_NOT_ON_FILE   (the core trusts only its SSI copy)
  * quantity differs from the booked trade         -> QTY_MISMATCH
  * otherwise                                      -> ACCEPTED
Response by 20:00 IST: same batch_id, one line per input line, status + reason.
In Sprint 3 swap the folders for S3 prefixes (s3://<bucket>/core/drop/ and /response/).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[3] / "data"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
CUTOFF = dt.time(18, 0)
FIELDS = ["batch_id", "line_no", "trade_id", "action", "counterparty_id", "ssi_account", "place_of_settlement",
          "quantity", "prepared_by", "approved_by", "approved_at"]


def _load(rel, key):
    with open(ROOT / rel, newline="") as f:
        return {r[key]: r for r in csv.DictReader(f)}


def check_line(line, trades, ssi):
    if any(not (line.get(k) or "").strip() for k in ("trade_id", "action", "counterparty_id", "prepared_by")) \
            or line.get("action") not in ("REINSTRUCT", "CANCEL"):
        return "REJECTED", "BAD_FORMAT"
    t = trades.get(line["trade_id"])
    if not t or t["counterparty_id"] != line["counterparty_id"]:
        return "REJECTED", "UNKNOWN_TRADE"
    if not (line.get("approved_by") or "").strip() or line["approved_by"] == line["prepared_by"]:
        return "REJECTED", "FOUR_EYES_FAIL"
    if line["action"] == "REINSTRUCT":
        rec = ssi[line["counterparty_id"]]
        if line["ssi_account"] != rec["account_number"] or line["place_of_settlement"] != rec["place_of_settlement"]:
            return "REJECTED", "SSI_NOT_ON_FILE"
        if str(line["quantity"]) != str(t["quantity"]):
            return "REJECTED", "QTY_MISMATCH"
    return "ACCEPTED", ""


def process_file(path: pathlib.Path, now: dt.datetime, response_dir: pathlib.Path, trades=None, ssi=None):
    trades = trades or _load("trades/trades.csv", "trade_id")
    ssi = ssi or _load("reference/counterparties_ssi.csv", "counterparty_id")
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        header_ok = reader.fieldnames == FIELDS
        lines = list(reader)
    late = now.astimezone(IST).time() > CUTOFF or now.astimezone(IST).weekday() >= 5
    out = []
    for ln in lines:
        if not header_ok:
            status, reason = "REJECTED", "BAD_FORMAT"
        elif late:
            status, reason = "DEFERRED", "LATE_FILE"
        else:
            status, reason = check_line(ln, trades, ssi)
        out.append({"batch_id": ln.get("batch_id", path.stem), "line_no": ln.get("line_no", ""),
                    "trade_id": ln.get("trade_id", ""), "status": status, "reason": reason,
                    "processed_at": now.astimezone(IST).isoformat(timespec="minutes")})
    response_dir.mkdir(parents=True, exist_ok=True)
    resp = response_dir / f"{path.stem}.resp.csv"
    with open(resp, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()) if out else ["batch_id", "status", "reason"])
        w.writeheader()
        w.writerows(out)
    return resp, out


def run(now: dt.datetime, base: pathlib.Path = ROOT / "mock_core"):
    results = {}
    for p in sorted((base / "drop").glob("*.csv")):
        resp, out = process_file(p, now, base / "response")
        (base / "archive").mkdir(exist_ok=True)
        shutil.move(str(p), base / "archive" / p.name)
        results[p.name] = out
        print(f"{p.name} -> {resp.name}: " + ", ".join(f"line {o['line_no']} {o['status']} {o['reason']}".strip() for o in out))
    if not results:
        print("Drop folder is empty.")
    return results


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--now", help="ISO time to simulate, e.g. 2026-12-01T17:50+05:30 (default: now)")
    a = ap.parse_args()
    run(dt.datetime.fromisoformat(a.now) if a.now else dt.datetime.now(IST))
