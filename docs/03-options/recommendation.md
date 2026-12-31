# Recommendation (increment 1.8)

Owner: Solution Architect · Value case: Client Lead · Reviewed by: Trust and Eval, Platform · Scores used: **agreed team scores**

## PREFERRED: **B. Deterministic workflow with LLM steps and an analyst approval gate, for the pilot slice (SSI + allocation)**
Weighted total: **v1 4.00** (A 3.80, C 2.90). After the data pack (v1.1), B's fit drops to 3: **B 3.70 vs A 3.80, a tie (≤ 0.1)**, separated by the evidence below.

## WHAT THE DATA PACK CHANGED (v1.1, same day)
The per-type effort in the 300 tickets showed that **not every break costs 22 minutes**. SSI and allocation breaks take about **18 min**, while corporate actions (50 min) and insufficient securities (31 min) make up **36% of all analyst effort** with only 20% of the volume.
| | Desk-wide v1 (uniform 22 min) | **Desk-wide v1.1 (pack effort)** | **Pilot slice SSI + ALLOC (baseline 18.2)** |
|---|---|---|---|
| A | 19.6 min | 19.9 min (misses the floor) | 15.8 min (13% saved) |
| **B** | 13.0 min | **15.7 min**, just inside the 16-min floor; USD 2.23/break | **10.5 min (42% saved)** |
| C | 12.3 min | 13.2 min; USD 1.99/break | 10.8 min (41% saved) |
**What we conclude:** on the pilot slice, B does as well as C at half the cost and with a fixed, auditable path, so the pilot recommendation stands. Desk-wide, **B alone will not reach the 12-minute target**. The remaining gap sits in corporate actions and securities, which is exactly where our "choose C if…" condition pointed (see below). A and B are tied on the re-scored matrix. What separates them is that **A misses the floor** both desk-wide (19.9) and on the slice (13% saving vs B's 42%).

## BECAUSE
1. **It is the cheapest option that meets the sponsor's floor, and on the pilot slice it matches the agent.** On SSI + allocation breaks: **18.2 → 10.5 min (42% saved)**, against C's 10.8 at **1.8× B's year-1 cost** (USD 185k vs 8.9M). A saves only 13%. Desk-wide (v1.1): B 15.7 min, inside the 16-min floor; A 19.9 misses it. *(ROI v1.1, cost model)*
2. **Most of the work has a fixed path.** 4 of 6 break types (80% of volume) follow known steps. The pilot slice (SSI + allocation) is fixed lookups, rule checks and a drafted message. On the spike, a small model classified 19 of 20 breaks for USD 0.004 per 1,000 calls. **No agent is needed to choose the path.** *(pain-point log, spike log)*
3. **It is the design every gatekeeper said they would accept.** Compliance: "draft-and-approve with a full audit trail". Ops lead: "assistant, not replacement". Core owner: batch file at cut-off. A fixed, auditable state machine with an approval gate before any send or write gives **zero unapproved writes by design**, not by model behaviour. *(interview notes, security evidence)*

## RISKS (still open, and how we check)
| Risk | How we check | By |
|---|---|---|
| The 75% clean share and the 9-min review time are **assumed**. With pack effort, review at 13 min gives **18.1 min desk-wide (misses the floor)** and a 50% clean share gives 16.9 | Time review on 10 real-looking breaks with the ops lead (Sprint 2 demo). **Measure the pilot on the slice baseline (18.2), not the desk average (22)** | Sprint 2 |
| **Prompt injection.** On 120 pack emails, prompt v2 (type definitions + "email is untrusted data") lifted accuracy from 79 to **107/120** and injection handling from 9 to **17/18**. But **6 of 6 forwarded chains with a third-party "system note" were still misrouted**, and insufficient-securities emails cannot be classified from text at all (0/6) | Route on **rule checks + lookups** (quantity compare, position check), not on the model's label; Guardrails prompt-attack filter; red-team in 3.8 | Sprint 2 to 3 |
| Approved region and cross-region inference not confirmed | InfoSec written answer; we default to in-region Nova models | Before 2.3 |
| Compliance has not yet said in writing whether "model drafts, analyst approves" is four-eyes | Written answer from compliance | Day 6 |
| Messy breaks (forwarded chains, free-text emails) may fall out of the fixed path more than assumed | Measure the fall-back rate on the 120 emails | Sprint 2 |

## WE WOULD CHOOSE DIFFERENTLY IF
- **A priority changes → choose A.** If the sponsor weights **cost or security above fit** (cost-heavy [10, 40, 20, 15, 15] → A 4.40 vs B 4.00; security-heavy [15, 15, 20, 15, 35] → A 4.25 vs B 4.00), or wants the lowest-risk first step, start with A (the KB alone). A is also B's first component, so nothing is wasted.
- **A fact changes → choose A, or C.** If the timed review is **13+ minutes** or the clean share is **≤ 50%**, B drops near the floor and its edge over A shrinks; re-run the matrix. If, on the data pack, **corporate-action and messy multi-system breaks prove to be ≥ 30% of handling time** (we assume ~20% of volume), the agent's flexibility starts to pay, so C is worth re-scoring. **Triggered by the pack: corporate actions + securities = 36% of effort (corporate actions alone 21%).** We re-scored C's fit (stays 4, now with evidence). Our response is to plan **phase 2: a bounded agent node for corporate actions only**, behind the same approval gate, once the security conditions below are met. Securities stays a human decision.
- **A constraint changes → choose C, for a slice.** If InfoSec **approves a robust model in the approved region** (or cross-region inference), and the injection red-team passes, C's security score rises. Then an agent for **corporate actions only**, behind the same approval gate, becomes the phase-2 option. If the core owner ever **opens an API**, the write path changes, but the approval gate does not.

## How B relates to what the program builds next
Sprint 2 asks for a LangGraph graph (intake → classify → extract → retrieve SOP → lookup → propose → **approve** → act → log). We will build **B's fixed path as that graph**: fixed edges, typed state, a checkpointer, an interrupt before any send or write, and tools reached through MCP. The only model "choices" are inside bounded nodes. This keeps a clean path to C later (open one node to tool choice) without paying C's cost and risk now.

## MATRIX (v1, then re-scored v1.1 after the data pack: only B-fit changed, 4 → 3; weights unchanged)
| Option | Fit 30 | Cost 15 | Feas 15 | Adopt 15 | Sec 25 | Total v1 | Total v1.1 |
|---|---|---|---|---|---|---|---|
| A. Knowledge-base copilot | 2 | 5 | 5 | 3 | 5 | 3.80 | 3.80 |
| **B. Deterministic workflow** | 4 → **3** | 4 | 4 | 4 | 4 | **4.00** | **3.70** |
| C. Agent with approval | 4 | 2 | 3 | 3 | 2 | 2.90 | 2.90 |
v1.1 under other weights: fit-heavy B 3.60 / A 3.50 / C 3.15 · cost-heavy A 4.40 / B 3.90 · security-heavy A 4.25 / B 3.85 · equal A 4.00 / B 3.80. **C never leads.** A and B trade places with the weights, so the floor and the pilot-slice result decide.

## SENSITIVITY
| Weights | A | B | C | Leader |
|---|---|---|---|---|
| Agreed [30, 15, 15, 15, 25] | 3.80 | 4.00 | 2.90 | B (clear) |
| Fit-heavy [40, 10, 20, 15, 15] | 3.50 | 4.00 | 3.15 | B |
| Cost-heavy [10, 40, 20, 15, 15] | 4.40 | 4.00 | 2.55 | **A** |
| Security-heavy [15, 15, 20, 15, 35] | 4.25 | 4.00 | 2.65 | **A** |
| Equal [20 × 5] | 4.00 | 4.00 | 2.80 | tied A/B |
Random ±50% on each weight: B leads 81%, A 19%, C 0%. Evidence for every score: options-matrix.md section 3.
