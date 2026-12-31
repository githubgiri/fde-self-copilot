# Problem statement (increment 1.5)

Owner: Client Lead (holds the pen) · Contributors: every role · Status: **DRAFT v2, awaiting client confirmation**

Checks: no solution named ✔ · every number has a source marker ✔ · scope out stated ✔ · measures include unapproved writes = 0 ✔ · one page ✔

| | |
|---|---|
| **FOR** | Settlement analysts on Northbridge's settlement operations desk, handling about **1,200 breaks a day** (S, ops dashboard) |
| **WHO NEED** | to find the cause of each break, decide the next action and get a correct message to the counterparty before the trade fails |
| **TODAY** | each break takes about **22 minutes** (S, ticket timestamps; to verify), most of it spent **gathering**: reading 40+ pages of SOPs and checking records in several systems (S, ops lead). About **35%** are escalated (S, ticket tags) |
| **CAUSING** | about **440 analyst-hours a day** (1,200 × 22 ÷ 60; ≈ 55 FTE) and about **6%** of breaks still open after T+2 (S, ageing report), which become fails: penalties, funding cost, client complaints and regulatory reporting. The shorter settlement cycle leaves even less time to fix |
| **WE WILL** | cut the time from a break appearing to a proposed, evidence-backed resolution and a ready-to-approve message, **keeping an analyst in control of every outbound message and every change** |
| **SCOPE IN** | Two break types: **SSI mismatch** and **missing or wrong allocation** (≈ 48% of breaks by the client's table, confirmed in the ticket data; the ops lead's "55%" is not supported. These breaks take ≈ 18 min each, not 22). Read-only lookups of trade capture and the SSI database. SOP answers that cite document and section. Drafted counterparty messages that an analyst approves. One analyst team, synthetic data in the sandbox |
| **SCOPE OUT** | Writes to Settlement Core or the SSI database (proposals only; the batch write is designed in Sprint 3 and always human-approved). Changing SSIs (SSI team only). Sending any message without approval. The other four break types (classified and routed only). Corporate-action interpretation. Funding and borrow decisions. Real client data. **"Full automation"** |
| **ASSUMING** | (1) 22 min is effort, not elapsed: **time a sample of 20** (A). (2) About 80% of the time is gathering and drafting: **time the steps** (A). (3) Analysts will trust proposals that show their evidence: **test in the Sprint 2 demo** (A). (4) A model draft approved by an analyst satisfies four-eyes: **compliance to confirm in writing** (A). (5) USD 0.136/min loaded cost (the sponsor's INR 12/min): **finance to confirm** (S) |
| **WITHIN** | Four-eyes on every outbound counterparty message. No autonomous writes to Settlement Core. Settlement Core is batch only (file at 18:00 IST, response by 20:00 IST). Data stays in the approved AWS region; SSI data is Confidential. Approved platforms only |
| **MEASURED** | Minutes per break on the **pilot slice 18.2 → ≤ 11** (floor ≤ 14; M, ticket data) · desk-wide **22 → ≤ 12** (floor ≤ 16; this phase projects ~16, the target needs phase 2) · cost per break **USD 3.00 → ≤ 2.00** · breaks open after T+2 **6% → ≤ 4%** · triage accuracy **≥ 92%** on a 40-case golden set · **unapproved writes or sends = 0, always** (full sheet: success-criteria.md) |
| **CONFIRMED** | Client role-player: `<name / role>` · Date: `<Day 3>` · Outcome: `confirmed / changed / rework` · Changes requested: `<list>` |

**Why "full automation" is out of scope (for the Day 3 confirmation):** compliance requires four-eyes on outbound messages and no autonomous writes. The core takes batch files only. 20% of breaks (insufficient securities, corporate actions) need human judgement. What we can do is take the gathering and drafting off the analysts, which is where the 22 minutes go.
