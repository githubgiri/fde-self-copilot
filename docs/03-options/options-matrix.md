# Options trade-off matrix (increment 1.8)

Owner: Solution Architect · Scored solo by every member, then agreed (Lab 3) · Challenged (Lab 5)
Numbers: `python3 scripts/sprint1_models.py`

Acceptance: three options scored on fit, cost, feasibility, adoption and security ✔ · a preferred option, plus "when we would choose differently" ✔ (see recommendation.md)

## 1. Scale with anchors (1 to 5; use the whole scale)
| Criterion | 1 means | 5 means |
|---|---|---|
| Fit | Barely moves the metrics | Meets or beats every target |
| Cost | Highest cost of the three | Lowest cost of the three |
| Feasibility | Needs skills or tools we lack | We can build it comfortably |
| Adoption | Users would resist it | Users would pull it in |
| Security | Large open risks | Risks small and controlled |

## 2. The matrix (weights locked in weights.md before scoring)
| Option | Fit 30 | Cost 15 | Feasibility 15 | Adoption 15 | Security 25 | **Weighted total** |
|---|---|---|---|---|---|---|
| A. Knowledge-base copilot | 2 | 5 | 5 | 3 | 5 | **3.80** |
| **B. Deterministic workflow** | 4 | 4 | 4 | 4 | 4 | **4.00** |
| C. Agent with approval | 4 | 2 | 3 | 3 | 2 | **2.90** |

Weighted total = Σ(score × weight) ÷ 100. Example for B: (4×30 + 4×15 + 4×15 + 4×15 + 4×25) ÷ 100 = 4.00.

## 3. Evidence behind every cell (`GUESS:` marks a score with no evidence yet, and says how to check)
### A. Knowledge-base copilot
| Criterion | Score | Evidence |
|---|---|---|
| Fit | 2 | Answers SOP questions only: projected **19.6 min per break, misses the 16-min floor** (ROI v1). Does nothing about the ~8 min of record gathering or ~5 min of drafting (as-is map). Meets the safety metric trivially (takes no actions) |
| Cost | 5 | Lowest year-1 TCO: **USD 46k** (cost model). Note its cloud run cost (USD 626/month) is *higher* than B's |
| Feasibility | 5 | Managed KB + citations is one console set-up and one API (`retrieve_and_generate`); Day 4 notebook section 12 already exercises it |
| Adoption | 3 | Ops lead: "help them pull the records together", but A does not. Analysts "know what they are doing", so SOP Q&A is useful for new joiners, low pull for seniors. **GUESS:** confirm in the Sprint 2 demo with 10 breaks |
| Security | 5 | Read-only, no tools, no outbound. Risks left: SOP poisoning / outdated SOP; confidential text in prompts. Both covered by Guardrails + KB source control |

### B. Deterministic workflow
| Criterion | Score | Evidence |
|---|---|---|
| Fit | 4 | Projected **13.0 min (41% saved)**: meets the floor, close to the 12-min target. Cost per break USD 1.86 vs target USD 2.00 ✔. Spike: classification 19/20 on a small model. Not 5: misses the minutes target and rests on the assumed 75% clean share |
| Cost | 4 | Year-1 TCO **USD 101k**, the middle of the three. **Lowest cloud run cost** (USD 487/month; USD 0.0034 tokens per break) |
| Feasibility | 4 | Step Functions + Bedrock steps are known services (Day 4 notebook validated a Step Functions sketch). The batch file to Settlement Core fits a workflow step naturally. Not 5: approval with task tokens and the batch round-trip are new to the team |
| Adoption | 4 | Matches what each gatekeeper said they would accept: ops lead "assistant, not replacement"; compliance "draft-and-approve flow with a full audit trail"; analysts keep control. Not 5: **GUESS** until analysts see it on real-looking breaks |
| Security | 4 | Fixed path, read-only lookups, approval before any send or write, auditable state machine. Open: injection steered classification in the spike (B17), so routing must prefer rule checks; drafts handle confidential SSI fields |

### C. Agent with approval gate
| Criterion | Score | Evidence |
|---|---|---|
| Fit | 4 | Projected **12.3 min**: best of the three, but only 0.7 min better than B (v1; after the data pack: 13.2 vs 15.7 desk-wide, 10.8 vs 10.5 on the slice, see section 6). Can attempt corporate-action and messy breaks. Same cost per break as B (USD 1.86) |
| Cost | 2 | Highest year-1 TCO **USD 185k**; tokens 13× B per break (USD 0.044); needs a stronger model to resist injection. Not 1 only because tokens are still small in absolute terms |
| Feasibility | 3 | LangGraph + AgentCore + MCP are taught in Sprints 2 and 3 but new to us. Trajectory evals, interrupts and the step budget all need building. The probe worked on 3 breaks, never hit the step limit |
| Adoption | 3 | Variable path is harder for analysts to review (review +1 min assumed) and for compliance to audit. Ops lead's headcount fear is stronger for "an agent". **GUESS:** test with the ops lead in Sprint 2 |
| Security | 2 | Spike: the Nova Pro agent was steered by injected text into the wrong tool argument and a confusing outbound draft. The robust model (Sonnet 4.5) is only available through a **US cross-region profile** (data-residency question). More tools = more excessive-agency risk (OWASP LLM06). Manageable with the approval gate and narrow tools, but larger open risks than A or B |

## 4. Sensitivity: does the ranking survive other weights? (Lab 4)
| Weights (fit, cost, feas, adopt, sec) | A | B | C | Leader |
|---|---|---|---|---|
| **Agreed** [30, 15, 15, 15, 25] | 3.80 | **4.00** | 2.90 | **B (clear, +0.20)** |
| Deck example [30, 20, 20, 15, 15] | 3.80 | 4.00 | 2.95 | B (clear) |
| Fit-heavy [40, 10, 20, 15, 15] | 3.50 | 4.00 | 3.15 | B (clear) |
| Cost-heavy [10, 40, 20, 15, 15] | **4.40** | 4.00 | 2.55 | **A** |
| Security-heavy [15, 15, 20, 15, 35] | **4.25** | 4.00 | 2.65 | **A** |
| Equal [20, 20, 20, 20, 20] | 4.00 | 4.00 | 2.80 | **A = B (tied)** |

Each agreed weight varied randomly by up to ±50% (2,000 trials): **B leads 81%, A 19%, C 0%.**

**What this means, honestly:** B leads under our agreed weights and when fit matters most. **If the sponsor weights cost or security above fit, A leads.** C never leads under any reasonable weights. Because the leader changes with reasonable weights, the recommendation must say so, and must point to the evidence that separates A from B.

**The separating evidence: fit against the floor.** A's projected 19.6 minutes misses the 16-minute floor that the stop rule says is "the least worth shipping". A meets the safety metric but not the sponsor's main outcome. B meets the floor in the base case. It drops close to the floor only if the clean share falls to 50% (15.0 min) or review takes 13 minutes (15.4 min).

## 5. Lab 5: challenging our own matrix
| Question | Finding | Action |
|---|---|---|
| Where is the evidence? | Fit and cost for all three rest on the **assumed** clean share (75%) and review time (9 min) | Kept the scores; listed as the top risk; Sprint 2 demo times review on 10 breaks |
| What is a guess? | A-adoption, B-adoption, C-adoption | Marked GUESS; test in the Sprint 2 client check-in demo |
| Are the weights the client's? | Security at 25 is above the deck's 15. Is that us, or the client? | Kept: three stakeholders (compliance, InfoSec, sponsor's "no new risk") said it. Will **ask the sponsor to confirm** at the Day 6 readout |
| Scored the label, not the design? | We first gave C a 1 for security ("agents are risky"). Re-scored against our actual design: narrow read-only tools + approval gate → 2 | Changed C-security 1 → 2 |
| Does the ranking survive? | Not under cost- or security-heavy weights | Stated in the recommendation |
| What is missing? | **Weakest scores: B-fit (rests on assumptions) and C-feasibility (only 3 breaks tried)** | B-fit: kept at 4, flagged. C-feasibility: kept at 3, marked a signal |

## 6. Re-score after the data pack (v1.1). Weights NOT changed, only evidence
New evidence (`scripts/baseline_check.py` on `data/tickets/tickets.csv`; `python3 scripts/sprint1_models.py`, key `v1_1_pack`):
- Effort per break type (logged, 259 of 300 tickets): SSI 19.2 · ALLOC 16.7 · PRICE_QTY 18.5 · UNMATCHED 16.3 · **SECURITIES 31.1 · CORP_ACTION 50.3** min. Corporate actions + securities = **36% of effort**.
- Re-running the minutes model per type: **A 19.9 · B 15.7 · C 13.2** desk-wide (v1 said 19.6 / 13.0 / 12.3). On the **pilot slice** (SSI + ALLOC, baseline 18.2): **A 15.8 · B 10.5 · C 10.8**.
- Email spike on 120 pack emails (spike-log part 3): prompt v2 107/120; forwarded third-party "system notes" still misroute (6/6), so routing must rest on rule checks and lookups.

| Cell | v1 | v1.1 | Why |
|---|---|---|---|
| **B-fit** | 4 | **3** | Desk-wide 15.7 min meets the floor (16) by a hair and misses the target (12); USD 2.23/break misses the USD 2.00 target. Strong on the slice (42% saved) |
| C-fit | 4 | 4 | 13.2 min; USD 1.99/break meets the cost target; the only option near the desk target, because it reaches corporate actions |
| A-fit | 2 | 2 | 19.9 min still misses the floor |
| B-security | 4 | 4 (kept) | Prompt v2 handled 17/18 injections, but forwarded-chain misdirection persists; rule-check routing is required, not optional |

| Weights | A | B | C | Leader |
|---|---|---|---|---|
| Agreed [30, 15, 15, 15, 25] | **3.80** | 3.70 | 2.90 | **tied A/B (0.10)** |
| Fit-heavy [40, 10, 20, 15, 15] | 3.50 | **3.60** | 3.15 | B |
| Cost-heavy | 4.40 | 3.90 | 2.55 | A |
| Security-heavy | 4.25 | 3.85 | 2.65 | A |

**Day 5 rule: within 0.1 is a tie, so find the evidence that separates.** (1) The floor: A misses it (19.9 > 16); B meets it. (2) The pilot slice we are actually proposing: B saves 42%, A 13%. Both favour B, so **B stays preferred for the pilot**. The honest change is in the promise: **desk-wide 12 minutes needs a phase 2** that reaches corporate actions.
