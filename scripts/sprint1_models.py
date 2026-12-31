"""Sprint 1 numbers in one place: token/cost model (1.7), ROI v1 (1.6), options matrix and
sensitivity (1.8). Every document in docs/02-value and docs/03-options quotes this output,
so the numbers never drift apart. Change an assumption here, rerun, and update the docs.

Run from the repo root:  python3 scripts/sprint1_models.py
Reads:  evals/results/options_probe.json (measured tokens from the A/B/C probe)
Writes: evals/results/sprint1_numbers.json

Source markers used in comments: S = said by the client, M = measured by us, A = assumed.
"""
from __future__ import annotations

import json
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parents[1]

# ---------------------------------------------------------------- assumptions
VOL = {"breaks_per_day": 1200,        # S: ops dashboard (to verify on ticket data)
       "days_per_month": 22,          # A: working days
       "days_per_year": 250}          # A: working days
BASELINE_MIN = 22.0                   # S: ticket timestamps (to verify: elapsed is not effort)
FX_INR_PER_USD = 88.0                 # A: used once, to convert the client's INR figures; check on the day
ANALYST_USD_PER_MIN = 12.0 / FX_INR_PER_USD   # S: sponsor said INR 12/min loaded -> USD 0.136/min

# USD per 1M tokens, us-east-1 on-demand. M: AWS Price List API, 2026-12-31.
PRICE = {"nova-micro": (0.035, 0.14), "nova-pro": (0.80, 3.20), "sonnet-4.5": (3.30, 16.50)}
PROBE_MODEL = {"nova-pro": "amazon.nova-pro-v1:0", "sonnet-4.5": "us.anthropic.claude-sonnet-4-5-20250929-v1:0"}

# Our stand-in SOPs are ~700 tokens; a real Knowledge Base returns ~5 chunks. A: +2,000 input
# tokens on every call that carries retrieved SOP text. Replace once the KB exists (Sprint 2).
EXTRA_RETRIEVAL_TOKENS = 2000

# Fixed monthly floors, USD. Published list prices, NOT confirmed via the API: verify in calculator.
OSS_OCU_HOUR, HOURS = 0.24, 730
FLOORS_USD = {
    "vector_store_oss_2ocu": 2 * OSS_OCU_HOUR * HOURS,       # A: OpenSearch Serverless minimum, redundant
    "logs_monitoring": 40.0,                                 # A: CloudWatch logs, metrics, alarms
}
STEP_FN_PER_TRANSITION = 0.000025                            # A: Step Functions Standard list price
AGENTCORE_VCPU_HR, AGENTCORE_GB_HR = 0.0895, 0.00945         # A: AgentCore Runtime list price (active CPU only)

# People run cost (support, model changes, eval re-runs), USD per month. A: share of one
# engineer at USD 3,409/month loaded (INR 3 lakh). This is the line most teams forget.
FTE_USD_MONTH = 300_000 / FX_INR_PER_USD
SUPPORT_USD = {"A": 0.25 * FTE_USD_MONTH, "B": 0.5 * FTE_USD_MONTH, "C": 1.0 * FTE_USD_MONTH}

# Build effort, person-days. A: from Platform effort notes (docs/03-options/effort-and-deployment.md)
BUILD_PD = {"A": 45, "B": 110, "C": 170}
RATE_USD_PER_PD = 50_000 / FX_INR_PER_USD                   # A: blended delivery rate, USD 568/person-day
CONTINGENCY = {"A": 0.10, "B": 0.20, "C": 0.30}              # A: higher where less proven

# ------------------------------------------------- minutes per break, per option (A, to time)
# Baseline 22 min split (A, to time on a sample of 20): read SOP 5, gather records 8,
# draft/send email 5, decide/update 4.
SHARE = {"SSI": .28, "ALLOC": .20, "PRICE_QTY": .17, "UNMATCHED": .15, "SECURITIES": .11, "CORP_ACTION": .09}  # S
FIXED_PATH = SHARE["SSI"] + SHARE["ALLOC"] + SHARE["PRICE_QTY"] + SHARE["UNMATCHED"]   # 0.80
OTHER = 1 - FIXED_PATH                                                                # 0.20


def minutes(option, clean=0.75, review=9.0, sop_saving=3.0, a_usage=0.8):
    manual_with_sop = BASELINE_MIN - sop_saving                     # 19: SOP answered, rest manual
    if option == "A":
        return BASELINE_MIN - sop_saving * a_usage                  # answers only; nothing gathered or drafted
    if option == "B":
        fixed = clean * review + (1 - clean) * manual_with_sop      # misfits fall back to manual
        return FIXED_PATH * fixed + OTHER * manual_with_sop
    if option == "C":
        c_clean = min(clean + 0.10, 1.0)                            # agent copes with more messy breaks
        fixed = c_clean * (review + 1) + (1 - c_clean) * manual_with_sop   # +1 min: variable path to review
        other = 0.6 * (review + 5) + 0.4 * manual_with_sop          # agent investigates CA / securities
        return FIXED_PATH * fixed + OTHER * other
    raise ValueError(option)


# ------------------------------------------------ v1.1: per-type effort measured in the data pack
def pack_effort():
    """Mean logged effort per break type from data/tickets/tickets.csv (M, synthetic pack)."""
    import csv
    path = ROOT / "data/tickets/tickets.csv"
    if not path.exists():
        return None
    acc = {}
    for r in csv.DictReader(open(path)):
        if r["effort_minutes_logged"]:
            acc.setdefault(r["break_code"], []).append(int(r["effort_minutes_logged"]))
    return {k: sum(v) / len(v) for k, v in acc.items()}


def minutes_by_type(option, eff, clean=0.75, review=9.0, sop_saving=3.0, a_usage=0.8, types=None):
    """Same assumptions as minutes(), but each type keeps its own manual baseline. `types` restricts to a slice."""
    types = types or list(SHARE)
    w = {t: SHARE[t] for t in types}
    tot = sum(w.values())
    out = 0.0
    for t in types:
        manual, fixed = eff[t], t in ("SSI", "ALLOC", "PRICE_QTY", "UNMATCHED")
        if option == "A":
            m = manual - sop_saving * a_usage
        elif option == "B":
            m = clean * review + (1 - clean) * (manual - sop_saving) if fixed else manual - sop_saving
        else:
            c_clean = min(clean + 0.10, 1.0)
            m = (c_clean * (review + 1) + (1 - c_clean) * (manual - sop_saving) if fixed
                 else 0.6 * (review + 5) + 0.4 * (manual - sop_saving))
        out += w[t] / tot * m
    return out


# ------------------------------------------------------------- token cost per break
def probe():
    return json.loads((ROOT / "evals/results/options_probe.json").read_text())["runs"]


def avg_tokens(runs, model_key, option):
    rs = [r[option] for r in runs if r["large_model"] == PROBE_MODEL[model_key]]
    n = len(rs)
    return {"calls": sum(r["calls"] for r in rs) / n, "in": sum(r["in"] for r in rs) / n, "out": sum(r["out"] for r in rs) / n}


def usd(model, tin, tout):
    pi, po = PRICE[model]
    return (tin * pi + tout * po) / 1e6


def token_cost_per_break(runs, design, extra=EXTRA_RETRIEVAL_TOKENS, volume_mult=1.0):
    """design = {'A': model, 'B': model, 'C': model} for the large steps."""
    out = {}
    # A: measured one question; assume 3 questions on 80% of breaks (Day 4) = 2.4 calls.
    a = avg_tokens(runs, design["A"], "A")
    out["A"] = 2.4 * usd(design["A"], a["in"] + extra, a["out"])
    # B: classify (nova-micro, ~100 in / 4 out measured) + answer (carries SOP) + draft on 60%.
    b = avg_tokens(runs, design["B"], "B")
    per_call_in, per_call_out = (b["in"] - 100) / 2, (b["out"] - 4) / 2
    out["B"] = (usd("nova-micro", 100, 4)
                + usd(design["B"], per_call_in + extra, per_call_out)
                + 0.6 * usd(design["B"], per_call_in, per_call_out))
    # C: measured loop; SOP text then rides along in every later call (assume 2 of 3 calls).
    c = avg_tokens(runs, design["C"], "C")
    out["C"] = usd(design["C"], c["in"] + 2 * extra, c["out"])
    return out


def monthly_usd(option, tok_per_break, volume_mult=1.0, vector_floor=None):
    n = VOL["breaks_per_day"] * VOL["days_per_month"] * volume_mult
    floor = (FLOORS_USD["vector_store_oss_2ocu"] if vector_floor is None else vector_floor) + FLOORS_USD["logs_monitoring"]
    lines = {"tokens": tok_per_break[option] * n, "floors": floor}
    if option == "B":
        lines["step_functions"] = n * 12 * STEP_FN_PER_TRANSITION            # A: 12 transitions per break
    if option == "C":
        lines["agentcore_runtime"] = n * (20 / 3600) * (1 * AGENTCORE_VCPU_HR + 2 * AGENTCORE_GB_HR)  # A: 20 s active, 1 vCPU, 2 GB
    lines["total"] = sum(lines.values())
    return lines


def build_usd(option, mult=1.0):
    return BUILD_PD[option] * RATE_USD_PER_PD * (1 + CONTINGENCY[option]) * mult


def roi(option, tok, clean=0.75, review=9.0, usd_min=ANALYST_USD_PER_MIN, build_mult=1.0):
    mins = minutes(option, clean=clean, review=review)
    saved = BASELINE_MIN - mins
    per_month_breaks = VOL["breaks_per_day"] * VOL["days_per_month"]
    benefit_month = saved * per_month_breaks * usd_min                         # capacity released
    run = monthly_usd(option, tok)
    run_month_usd = run["total"] + SUPPORT_USD[option]
    net_month = benefit_month - run_month_usd
    build = build_usd(option, build_mult)
    return {
        "minutes": round(mins, 1), "saved_min": round(saved, 1), "saved_pct": round(saved / BASELINE_MIN * 100),
        "capacity_hours_per_day": round(saved * VOL["breaks_per_day"] / 60), "fte_equiv": round(saved * VOL["breaks_per_day"] / 60 / 8, 1),
        "benefit_year_usd": round(benefit_month * 12), "run_year_usd": round(run_month_usd * 12), "build_usd": round(build),
        "net_year_usd": round(net_month * 12), "payback_months": round(build / net_month, 1) if net_month > 0 else None,
        "roi_year1_pct": round((net_month * 12 - build) / build * 100),
        "run_cost_per_break_usd": round(run_month_usd / per_month_breaks, 3),
        "token_cost_per_break_usd": round(tok[option], 4),
        "cost_per_break_usd": round(mins * usd_min + run_month_usd / per_month_breaks, 2),
        "year1_tco_usd": round(build + run_month_usd * 12),
    }


# -------------------------------------------------------------------- the matrix
CRITERIA = ["fit", "cost", "feasibility", "adoption", "security"]
WEIGHTS = {"fit": 30, "cost": 15, "feasibility": 15, "adoption": 15, "security": 25}   # locked before scoring
SCORES = {"A": [2, 5, 5, 3, 5], "B": [4, 4, 4, 4, 4], "C": [4, 2, 3, 3, 2]}           # agreed; evidence in options-matrix.md
WEIGHT_SETS = {
    "Agreed": WEIGHTS,
    "Deck example": dict(zip(CRITERIA, [30, 20, 20, 15, 15])),
    "Fit-heavy": dict(zip(CRITERIA, [40, 10, 20, 15, 15])),
    "Cost-heavy": dict(zip(CRITERIA, [10, 40, 20, 15, 15])),
    "Security-heavy": dict(zip(CRITERIA, [15, 15, 20, 15, 35])),
    "Equal": dict(zip(CRITERIA, [20, 20, 20, 20, 20])),
}


def totals(w):
    return {o: sum(s * w[c] for s, c in zip(SCORES[o], CRITERIA)) / 100 for o in SCORES}


def leader(t):
    r = sorted(t, key=t.get, reverse=True)
    return r[0], "tied" if t[r[0]] - t[r[1]] <= 0.1 + 1e-9 else "clear"


def main():
    runs = probe()
    design = {"A": "nova-pro", "B": "nova-pro", "C": "sonnet-4.5"}   # as we would build each option
    tok = token_cost_per_break(runs, design)
    tok_alt = token_cost_per_break(runs, {"A": "sonnet-4.5", "B": "sonnet-4.5", "C": "nova-pro"})
    res = {"design": design, "token_usd_per_break": tok, "token_usd_per_break_alt_models": tok_alt,
           "measured_avg": {f"{o}/{m}": avg_tokens(runs, m, o) for o in "ABC" for m in PROBE_MODEL},
           "monthly_usd": {o: monthly_usd(o, tok) for o in "ABC"},
           "roi": {o: roi(o, tok) for o in "ABC"}}

    # cost sensitivity (option B, one change at a time), USD/month
    base = monthly_usd("B", tok)["total"]
    tokB2 = token_cost_per_break(runs, {"A": "nova-pro", "B": "sonnet-4.5", "C": "sonnet-4.5"})
    tokX3 = token_cost_per_break(runs, design, extra=EXTRA_RETRIEVAL_TOKENS * 3)
    res["cost_sensitivity_B"] = {
        "Base": base,
        "Answer and draft on Sonnet 4.5 instead of Nova Pro": monthly_usd("B", tokB2)["total"],
        "Retrieved SOP text x3 (+6,000 tokens)": monthly_usd("B", tokX3)["total"],
        "Vector store on S3 Vectors (~$5) instead of OpenSearch Serverless": monthly_usd("B", tok, vector_floor=5)["total"],
        "Twice the volume (shorter settlement cycle)": monthly_usd("B", tok, volume_mult=2)["total"],
    }

    # ROI sensitivity, option B: payback months
    res["roi_sensitivity_B"] = {
        "Base": roi("B", tok)["payback_months"],
        "Clean share 50% not 75%": roi("B", tok, clean=0.5)["payback_months"],
        "Review takes 13 min not 9": roi("B", tok, review=13)["payback_months"],
        "Analyst cost USD 0.09/min (INR 8) not 0.136": roi("B", tok, usd_min=8 / FX_INR_PER_USD)["payback_months"],
        "Analyst cost USD 0.23/min (INR 20, deck)": roi("B", tok, usd_min=20 / FX_INR_PER_USD)["payback_months"],
        "Build cost +50%": roi("B", tok, build_mult=1.5)["payback_months"],
    }
    res["roi_sensitivity_B_minutes"] = {"clean 50%": round(minutes("B", clean=0.5), 1), "review 13": round(minutes("B", review=13), 1)}

    # matrix
    res["weights"] = WEIGHTS
    res["scores"] = SCORES
    sens = {}
    for name, w in WEIGHT_SETS.items():
        t = totals(w)
        sens[name] = {"weights": list(w.values()), **{o: round(v, 2) for o, v in t.items()}, "leader": "%s (%s)" % leader(t)}
    res["matrix_sensitivity"] = sens
    random.seed(5)
    wins = {o: 0 for o in SCORES}
    for _ in range(2000):
        j = {c: WEIGHTS[c] * random.uniform(0.5, 1.5) for c in CRITERIA}
        s = sum(j.values())
        wins[leader(totals({c: v * 100 / s for c, v in j.items()}))[0]] += 1
    res["jitter_wins_pct"] = {o: round(n / 20) for o, n in wins.items()}

    eff = pack_effort()
    if eff:
        base_desk = sum(SHARE[t] * eff[t] for t in SHARE)
        slice_t = ["SSI", "ALLOC"]
        base_slice = sum(SHARE[t] * eff[t] for t in slice_t) / sum(SHARE[t] for t in slice_t)
        v11 = {"effort_by_type": {k: round(v, 1) for k, v in eff.items()}, "desk_baseline": round(base_desk, 1),
               "slice_baseline_ssi_alloc": round(base_slice, 1),
               "effort_share_ca_sec": round((SHARE["CORP_ACTION"] * eff["CORP_ACTION"] + SHARE["SECURITIES"] * eff["SECURITIES"]) / base_desk, 3)}
        for o in "ABC":
            m = minutes_by_type(o, eff)
            ms = minutes_by_type(o, eff, types=slice_t)
            run = monthly_usd(o, tok)["total"] + SUPPORT_USD[o]
            n = VOL["breaks_per_day"] * VOL["days_per_month"]
            saved = base_desk - m
            net_month = saved * n * ANALYST_USD_PER_MIN - run
            v11[o] = {"desk_minutes": round(m, 1), "desk_saved": round(saved, 1), "desk_saved_pct": round(saved / base_desk * 100),
                      "slice_minutes": round(ms, 1), "slice_saved_pct": round((base_slice - ms) / base_slice * 100),
                      "cost_per_break_usd": round(m * ANALYST_USD_PER_MIN + run / n, 2),
                      "net_year_usd": round(net_month * 12), "payback_months": round(build_usd(o) / net_month, 1)}
        v11["review13_B_desk"] = round(minutes_by_type("B", eff, review=13), 1)
        v11["clean50_B_desk"] = round(minutes_by_type("B", eff, clean=0.5), 1)
        RESCORE = {"A": [2, 5, 5, 3, 5], "B": [3, 4, 4, 4, 4], "C": [4, 2, 3, 3, 2]}
        v11["rescored"] = RESCORE
        v11["rescored_totals"] = {name: {o: round(sum(x * w[c] for x, c in zip(RESCORE[o], CRITERIA)) / 100, 2) for o in RESCORE}
                                  for name, w in WEIGHT_SETS.items()}
        res["v1_1_pack"] = v11

    (ROOT / "evals/results/sprint1_numbers.json").write_text(json.dumps(res, indent=2, default=float))
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
