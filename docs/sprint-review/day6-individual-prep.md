# Day 6: individual solution design and trade-off assessment (prep)

Done **alone**. Expect a new or modified scenario. Show the method, not memorised answers.

## The method on one page
1. **Problem before solution:** who, job, today's number, consequence, change with no technology named, constraints, measures.
2. **Size the pain:** volume × minutes ÷ 60 = hours/day; ÷ 8 = FTE. Mark S/M/A.
3. **Ladder:** rules → RPA → workflow → LLM step → agent. Lowest rung that works, per sub-problem. Reject at least two as agent candidates.
4. **Success criteria:** metric, baseline, floor, target, method, owner, date + **one hard gate** (unapproved writes = 0) + a stop rule.
5. **Options on the spectrum:** SaaS → managed AWS → workflow → agent on AgentCore → custom.
6. **Cost:** tokens × price by step + fixed floors (vector store) + people (build, support). Name what moves it most.
7. **Matrix:** weights from the client, locked first; 1 to 5 anchors; evidence per cell; weighted total = Σ(score × weight) ÷ 100.
8. **Sensitivity:** fit-, cost- and security-heavy weights; does the leader change? Gap ≤ 0.1 = tied → find separating evidence.
9. **Recommendation:** answer, three reasons with evidence, risks with checks, and choose-differently-if: a **priority**, a **fact**, a **constraint**.

## Formulas to know cold
| What | Formula | Example |
|---|---|---|
| Call cost | in × price_in + out × price_out (per 1M) | 4,000 in, 400 out at 3/15 → 0.012 + 0.006 = **USD 0.018** |
| Net time saved | baseline − (coverage × assisted + (1 − coverage) × manual) | 22 − (0.6×9 + 0.4×22) = **7.8 min** |
| Hours saved/day | min saved × volume ÷ 60 | 7.8 × 1,200 ÷ 60 = **156 h** |
| Payback | build ÷ monthly net benefit | 6M ÷ 1.5M = **4 months** |
| Year-1 ROI | (annual net − build) ÷ build | (45.3 − 12) ÷ 12 = **278%** |
| Resolution rate | (contained − reopened) ÷ total | (700 − 140) ÷ 1,000 = **56%** |
| Precision / recall | TP ÷ flagged / TP ÷ actual | 48/136 = 35% · 48/60 = 80% |

## Trade-off questions to rehearse (answer out loud in 60 s each)
1. The sponsor now says cost matters most. What changes? *(A leads at cost-heavy weights; say so; A is B's first block.)*
2. The core owner offers an API next quarter. *(Constraint change: the write path changes, the approval gate does not.)*
3. Your clean-share assumption is 50%. *(B drops to 15.0 min; still above floor; payback 3.3 months; re-score fit; consider A first.)*
4. InfoSec bans cross-region inference. *(C's robust model is unavailable; strengthens B; Nova in-region.)*
5. Where exactly does the agent stop and the workflow start? *(Agent only inside bounded nodes: reading email, drafting. Never routing writes. Batch write is deterministic and approved.)*
6. What did you not test? *(Real KB retrieval size, messy emails at scale, review time, approved region, four-eyes interpretation.)*
