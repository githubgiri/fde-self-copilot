# Value case for the preferred option (Client Lead · Day 5 daily assignment)

Option B, a deterministic workflow with LLM steps and an analyst approval gate · Source numbers: roi-model-v1.md, cost-model.md

## The case in five lines
1. **Today:** 1,200 breaks a day × 22 minutes ≈ 440 analyst-hours a day; USD 3.00 of analyst time per break; 6% still open after T+2.
2. **With B:** on the pilot slice (SSI + allocation) **18.2 → 10.5 minutes (42% saved)**. Desk-wide (data pack v1.1) about **15.7 minutes**, so **6.5 minutes saved (29%)**, which is about **130 analyst-hours a day (≈ 16 FTE of capacity)**. Cost per break about **USD 2.23** (floor USD 2.50 met; the USD 2.00 target needs phase 2).
3. **What it costs:** build about **USD 75k** once (incl. 20% contingency). Run about **USD 2,200 a month** (cloud ≈ USD 490, mostly the vector store; tokens ≈ USD 0.0034 per break; plus half an engineer for support).
4. **Return:** about **USD 256k net capacity value a year**, **payback about 3.5 months** (v1 said USD 363k and 2.5 months before the ticket data showed SSI/allocation breaks are cheaper than average). If review takes 13 minutes, desk-wide minutes miss the floor: this is the number the pilot must measure first.
5. **What it does not do:** it does not send or write anything without an analyst's approval, does not change SSIs, and does not handle corporate actions or funding decisions. The pilot touches no real client data.

## Why this is a capacity case, not a headcount case
The ops lead asked: "If this is about cutting my team, say so now." It is not. The ~130 hours a day are **capacity released**. The shorter settlement cycle compresses the same breaks into less time, so the desk needs that capacity to keep breaks from ageing. We will report the value as:
- **breaks open after T+2** (6% → ≤ 4%: about 24 fewer ageing breaks a day, i.e. fewer fails: loss avoided, not yet priced)
- **escalations** (35% → ≤ 28%)
- **minutes per break** and **cost per break**
Cash savings (overtime, contractors) are counted only if the Head of Ops confirms they exist.

## Why B and not the alternatives (for the sponsor)
| If the sponsor asks… | Answer |
|---|---|
| "Why not full automation?" | Compliance requires four-eyes on outbound messages and no autonomous writes. The core takes batch files only. **We automate the gathering and drafting**, where the 22 minutes go, and keep the approval click. |
| "Why not the cheapest option, the knowledge base?" | It answers SOP questions but leaves the record gathering and drafting manual. That gets to about 20 minutes desk-wide (16 on the slice, only 13% saved), which misses the 16-minute floor. It is also B's first building block, so if you prefer the lowest-risk start, we begin there. |
| "Why not an agent? It is more flexible." | On the pilot slice it does no better than B (10.8 vs 10.5 minutes) and costs nearly twice as much in year one, and it was easier to mislead with injected email text. Desk-wide it gains about 2.5 minutes, almost all on corporate actions (50 minutes each, 21% of effort), so we plan a bounded agent for corporate actions as phase 2. |

## Pilot ask
**8 weeks · one analyst team · SSI mismatches and allocation breaks (≈ 48% of volume) · about USD 52k** (pilot build ≈ USD 48k + two months' run ≈ USD 4,300) · go/no-go at week 8.
Go if: slice minutes per break ≤ 14 (floor, vs 18.2 baseline) on two consecutive weekly samples, triage accuracy ≥ 85% on the golden set, **zero unapproved sends or writes**, and the ops lead's team wants to keep it.

## Sources and confidence
Volume, baseline, ageing, escalation, analyst cost: **said** by the client. Tokens and model prices: **measured**. Clean share (75%), review time (9 min), build effort, support effort: **assumed**. These are exactly what the pilot measures.
