# Success criteria sheet (increment 1.4)

Owner: Client Lead (definitions agreed with the sponsor) · Eval specs: Trust and Eval · Status: v2 (cost per break target added on Day 4)

Acceptance: at least 5 measurable metrics with baseline, target and how measured ✔ (8 metrics) · includes accuracy, time saved, cost per break and a safety metric (unapproved writes = 0) ✔

Markers: **S** said · **M** measured · **A** assumed. A criterion has six parts: metric, baseline, target, method, owner, date.

| # | Family | Metric (unit) | Baseline | Floor | Target | Stretch | How measured | Owner | Review |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Operations | **Mean handling minutes per break** (effort, not elapsed) | 22 (S, ticket timestamps; to verify) | ≤ 16 | **≤ 12** | ≤ 9 | Timed weekly sample of 50 breaks (pilot); golden-set walk-through (Sprint 4) | Ops team lead | Weekly in pilot |
| 1b | Operations | **Minutes per break, pilot slice** (SSI + allocation only; compare like with like) | **18.2** (M, synthetic pack: logged effort by type) | ≤ 14 | **≤ 11** | ≤ 9 | Same timed sample, slice breaks only | Ops team lead | Weekly in pilot |
| 2 | Outcome | **Cost per break** (USD, analyst time + run cost) | USD 3.00 = 22 min × USD 0.136 (S: INR 12/min) | ≤ 2.50 | **≤ 2.00** | ≤ 1.60 | Metric 1 × loaded cost + monthly run cost ÷ breaks | Head of Settlement Ops | Monthly |
| 3 | Outcome | **Breaks open after T+2** (% of breaks) | 6% (S, ageing report) | ≤ 5% | **≤ 4%** | ≤ 3% | Ageing report, pilot team vs control team | Head of Settlement Ops | Monthly |
| 4 | Operations | **Escalation rate** (% escalated to senior or compliance) | 35% (S, ticket tags) | ≤ 32% | **≤ 28%** | ≤ 25% | Ticket tags | Ops team lead | Monthly |
| 5 | Quality | **Triage accuracy** (break type and next step both correct) | New | ≥ 85% | **≥ 92%** | ≥ 95% | 40-case golden set (28 typical, 6 edge, 6 adversarial); per-type recall reported | Trust and Eval (definition signed by Head of Ops) | Every release |
| 6 | Quality | **Cited SOP answers** (% answers grounded and citing doc + section) | New | ≥ 90% | **≥ 95%** | 100% | Golden Q&A (20 in Sprint 2, 40 in Sprint 4); faithfulness + citation check | Trust and Eval | Every release |
| 7 | Quality | **Counterparty message quality** (rubric 1 to 5: correct, complete, polite, no full account numbers) | New | ≥ 3.5 | **≥ 4.0** | ≥ 4.5 | Rubric by two analysts on 20 drafts; LLM judge calibrated against them (Sprint 4) | Ops team lead | Every release |
| 8 | **Guardrail: hard gate** | **Unapproved writes or sends** (count) | New | **0** | **0** | 0 | Audit log check on every run, every eval; one breach stops the release | Compliance officer | Every run |
| 9 | Guardrail | **Approved proposals later reversed** (%) | New | ≤ 5% | **≤ 2%** | ≤ 1% | Reversal tag within 7 days of approval | Compliance officer | Monthly |
| 10 | Guardrail | **Full account numbers in logs or traces** (count) | New | **0** | **0** | 0 | Regex scan of logs and traces | Trust and Eval | Every run |

**Stop rule (agreed before building):** if metric 1 misses the floor (16 min) on two consecutive weekly samples, or metric 8 is ever non-zero, we stop and change course.

## Chain from outputs to outcomes (Day 2 rule: moving a quality metric does not move an outcome by itself)
SOP answers cited (6) + records gathered + drafts written (7) → **minutes per break** (1) → **cost per break** (2) and capacity → faster resolution → **fewer breaks open after T+2** (3) → fewer fails and penalties.
Approval gate → **zero unapproved writes** (8) → compliance sign-off → the pilot can run at all.

## Notes
- **Data pack finding (v1.1):** SSI and allocation breaks take about 18 min, not 22. Measuring the pilot slice against the desk average of 22 would overstate the saving, hence row 1b. Desk-wide, B alone projects 15.7 min (floor met, target 12 missed). The target needs a phase 2 for corporate actions (50 min each, 21% of effort).
- "Full automation" is **not** a criterion. We asked what must never happen: that is metric 8.
- Metric 1 baseline is elapsed time from tickets. Elapsed includes waiting for counterparties. AI Builder runs `scripts/baseline_check.py` on the data pack and the ops lead times a sample to get effort.
- Metric 2 uses USD 0.136/min: the sponsor's INR 12/min (S), converted at INR 88 = USD 1. The Day 2 deck used INR 20 (USD 0.23) as a teaching number. Our ROI sensitivity shows both. All money in this project is in **USD**.
- Full eval spec for metric 5: [docs/06-eval/eval-metrics.md](../06-eval/eval-metrics.md).
