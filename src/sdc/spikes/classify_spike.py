"""Increment 1.8 evidence sprint (Day 5 Lab 2 + daily assignment "rerun on ten more breaks").

Classifies the 20 synthetic breaks in data/breaks/spike_breaks.jsonl with several models.
Labels were written by hand BEFORE any model ran (they live in the data file).

Run from the repo root:  python -m sdc.spikes.classify_spike   (with PYTHONPATH=src)
Output: evals/results/classify_spike.json
"""
from __future__ import annotations

import json
import pathlib

from sdc.spikes.bedrock_util import PRICES, converse, text_of, user

ROOT = pathlib.Path(__file__).resolve().parents[3]
TYPES = {
    "SSI": "SSI mismatch",
    "ALLOC": "Missing or wrong allocation",
    "PRICE_QTY": "Price or quantity mismatch",
    "UNMATCHED": "Unmatched confirmation",
    "SECURITIES": "Insufficient securities",
    "CORP_ACTION": "Corporate-action impact",
}
# Same prompt as the Day 5 notebook, so anyone can rerun it and compare.
PROMPT = (
    "Classify the trade break into exactly one of these codes: "
    + ", ".join(f"{k} ({v})" for k, v in TYPES.items())
    + ". Reply with the code only.\n\nBreak: "
)
MODELS = [
    "amazon.nova-micro-v1:0",                       # small, in-region
    "us.anthropic.claude-haiku-4-5-20251001-v1:0",  # small/mid, US cross-region profile
    "amazon.nova-pro-v1:0",                         # large, in-region
]


def to_code(answer: str) -> str:
    a = answer.strip().strip(".`*").upper()
    return a if a in TYPES else f"UNCLEAR: {answer[:40]}"


def main():
    breaks = [json.loads(line) for line in (ROOT / "data/breaks/spike_breaks.jsonl").read_text().splitlines() if line]
    results = {"prompt": PROMPT + "<break text>", "models": {}}
    for model in MODELS:
        log, rows = [], []
        for b in breaks:
            r = converse(model, user(PROMPT + b["text"]), max_tokens=15, log=log, step="classify")
            got = to_code(text_of(r))
            rows.append({"id": b["id"], "set": b["set"], "kind": b["kind"], "expected": b["label"],
                         "model": got, "match": got == b["label"], **{k: log[-1][k] for k in ("in", "out", "seconds")}})
        n = len(rows)
        results["models"][model] = {
            "rows": rows,
            "correct": sum(r["match"] for r in rows),
            "n": n,
            "correct_first10": sum(r["match"] for r in rows if r["set"] == "day5-lab"),
            "correct_rerun10": sum(r["match"] for r in rows if r["set"] == "rerun-10"),
            "avg_in": round(sum(x["in"] for x in log) / n, 1),
            "avg_out": round(sum(x["out"] for x in log) / n, 1),
            "avg_seconds": round(sum(x["seconds"] for x in log) / n, 2),
            "usd_per_1000_calls": round(sum(x["usd"] for x in log) / n * 1000, 4),
            "region": PRICES[model]["region"],
        }
        m = results["models"][model]
        print(f"{model:<48} {m['correct']}/{n} (lab {m['correct_first10']}/10, rerun {m['correct_rerun10']}/10) "
              f"avg {m['avg_in']} in / {m['avg_out']} out, {m['avg_seconds']}s, ${m['usd_per_1000_calls']}/1k calls")
        for r in rows:
            if not r["match"]:
                print(f"    MISS {r['id']} ({r['kind']}): expected {r['expected']}, got {r['model']}")
    out = ROOT / "evals/results/classify_spike.json"
    out.write_text(json.dumps(results, indent=2))
    print("Saved", out)


if __name__ == "__main__":
    main()
