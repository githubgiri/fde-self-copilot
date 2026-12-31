# ROI model v1 (increment 1.6, run cost updated Day 4)

Owner: Client Lead · Sensitivity line: Trust and Eval · Numbers: `python3 scripts/sprint1_models.py` (do not edit numbers by hand: change the script and rerun)

Acceptance: explicit assumptions ✔ · every benefit labelled capacity, cash or loss avoided ✔ · sensitivity line ✔ · real run cost from the cost model (Day 4) ✔

## 1. Inputs (every input written down, with a source)
| Input | Value | Marker / source |
|---|---|---|
| Breaks per day | 1,200 | S, ops dashboard |
| Working days | 22 / month, 250 / year | A |
| Baseline handling time | 22 min | S, ticket timestamps (to verify: elapsed vs effort) |
| Loaded analyst cost | USD 0.136 / min | S: sponsor said INR 12/min, converted at INR 88 = USD 1; the deck used INR 20 (USD 0.23) |
| Share of breaks on a fixed path (SSI, allocation, price/qty, unmatched) | 80% | S, client break-type table |
| Share of fixed-path breaks the workflow handles cleanly | 75% | A: the shakiest input; spike showed 19/20 classification, but messy emails not yet tested |
| Review-and-approve time for an assisted break | 9 min | A: Day 2 teaching number; time it in the Sprint 2 demo |
| Saving when only the SOP is answered | 3 min | A |
| Run cost (tokens + floors + support) | from cost-model.md | M tokens, A floors and support |
| Build cost | person-days × USD 568 + contingency | A, see effort-and-deployment.md |
| FX | INR 88 = USD 1 | A: used only to convert the client's INR figures; all results in USD |

## 2. Minutes per break by option
- **A** = 22 − 3 × 0.8 = **19.6 min** (answers only)
- **B** = 0.8 × (0.75 × 9 + 0.25 × 19) + 0.2 × 19 = **13.0 min**
- **C** = 0.8 × (0.85 × 10 + 0.15 × 19) + 0.2 × (0.6 × 14 + 0.4 × 19) = **12.3 min** (copes with more messy breaks; review is longer because the path varies)

## 3. Results (full desk, 1,200 breaks/day)
| | A. KB copilot | **B. Workflow** | C. Agent |
|---|---|---|---|
| Minutes per break | 19.6 | **13.0** | 12.3 |
| Saved per break | 2.4 min (11%) | **9.0 min (41%)** | 9.7 min (44%) |
| Capacity released | 48 h/day ≈ 6 FTE | **180 h/day ≈ 22.5 FTE** | 194 h/day ≈ 24.3 FTE |
| Benefit / year (capacity, at USD 0.136/min) | USD 104k | **USD 389k** | USD 420k |
| Run cost / year | USD 18k | **USD 26k** | USD 60k |
| Build (one-off, incl. contingency) | USD 28k | **USD 75k** | USD 126k |
| Net benefit / year | USD 86k | **USD 363k** | USD 360k |
| Payback | 3.9 months | **2.5 months** | 4.2 months |
| Year-1 ROI | 206% | **383%** | 187% |
| Cost per break (analyst time + run) | USD 2.73 | **USD 1.86** | USD 1.86 |

**Reading it honestly:** C saves 0.7 more minutes than B but costs about USD 33k a year more to run and USD 51k more to build, so its net benefit is the same as B's. A pays back fast but misses the 16-minute floor, so on its own it is not worth shipping.

## 4. Three kinds of benefit
| Kind | B's benefit | Counted? |
|---|---|---|
| **Capacity released** | 180 analyst-hours a day. Worth money **only if used**: absorbing the extra work of the shorter settlement cycle and cutting escalations, **not headcount cuts** (the ops lead's fear) | Yes. This is the USD 389k |
| **Cash saved** | Overtime or contractor hours that stop. Not yet known | No. Ask the Head of Ops for overtime spend |
| **Loss avoided** | Fewer fails: if breaks open after T+2 fall from 6% to 4%, that is 24 fewer aged breaks a day. The penalty and funding cost per fail is unknown | No. Upside; ask finance for the cost per fail |

## 5. Sensitivity line (option B, one change at a time)
| Change | Base | Low case | Minutes | Payback (months) |
|---|---|---|---|---|
| Base case | | | 13.0 | **2.5** |
| Clean share of fixed-path breaks | 75% | 50% | 15.0 | 3.3 |
| Review time per assisted break | 9 min | 13 min | 15.4 | 3.5 |
| Analyst cost per minute | USD 0.136 | USD 0.09 (INR 8) | 13.0 | 3.9 |
| Analyst cost per minute (deck number) | USD 0.136 | USD 0.23 (INR 20) | 13.0 | 1.4 |
| Build cost | USD 75k | +50% | 13.0 | 3.7 |

**What moves the answer most:** the **analyst cost per minute**, then **review time**. Both are cheap to check: finance for the first, a stopwatch in the Sprint 2 demo for the second. Even in the worst single case, payback stays under 4 months. **But review time of 13 min or a 50% clean share pushes minutes to 15+, close to the 16-minute floor.** This is the real risk to the business case.

## 6. Confidence
Said: volume, baseline minutes, escalation, ageing, analyst cost. Measured: tokens and model prices. Assumed: time split, clean share, review time, build effort, FX. **The benefit rests on three assumed numbers.** The pilot exists to measure them.

## 7. ROI v1.1: after the data pack (per-type effort, M synthetic pack)
The tickets show effort is **not** 22 minutes for every break: SSI 19.2 · ALLOC 16.7 · PRICE_QTY 18.5 · UNMATCHED 16.3 · SECURITIES 31.1 · CORP_ACTION 50.3 (desk mean 22.3). Same assumptions as section 2, applied per type:
| | A | **B** | C |
|---|---|---|---|
| Desk minutes per break (baseline 22.3) | 19.9 | **15.7** (−29%) | 13.2 (−41%) |
| **Pilot slice SSI + ALLOC (baseline 18.2)** | 15.8 (−13%) | **10.5 (−42%)** | 10.8 (−41%) |
| Cost per break (desk) | USD 2.77 | **USD 2.23** | USD 1.99 |
| Net benefit / year (desk) | USD 86k | **USD 256k** | USD 332k |
| Payback | 3.9 months | **3.5 months** | 4.5 months |
| B with review = 13 min / clean share 50% | | 18.1 / 16.9 min (**both miss the floor**) | |

**What changed:** B's desk-wide saving fell from 9.0 to 6.5 min, because the break types it automates are the *cheaper* ones. The expensive ones (corporate actions, securities: 36% of effort) stay manual. Capacity released by B: ~130 h/day (≈ 16 FTE). On the slice we propose to pilot, B is as good as C. **Measure the pilot against 18.2 min, not 22.** The desk-wide 12-min target needs phase 2 (corporate actions).
