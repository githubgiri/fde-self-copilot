# Value narrative (increment 1.6)

Owner: Client Lead · One page, one minute, client's numbers first, no model names.

| Beat | Line |
|---|---|
| **TODAY** | About 1,200 breaks a day reach the desk, and each takes an analyst about 22 minutes. That is roughly 440 analyst-hours a day, most of it spent gathering records and searching 40+ pages of SOPs rather than fixing anything. |
| **COST** | About 6% of breaks are still open after T+2, and those become fails: penalties, funding cost, client complaints and regulatory reporting. About 35% are escalated. The shorter settlement cycle leaves less time to fix each one. Today a break costs about USD 3.00 in analyst time. |
| **CHANGE** | For SSI mismatches and allocation breaks, analysts receive the records already gathered, the relevant SOP section cited and a draft counterparty message. **They approve, edit or reject every message and every change.** Nothing is sent or written on its own. |
| **PROOF** | We will measure minutes per break on the pilot slice (about 18 → 11 or less; desk-wide 22 → about 16 in this phase), cost per break (USD 3.00 → 2.00 or less), breaks open after T+2 (6% → 4% or less) and triage accuracy (92% or more on a labelled set). The non-negotiable is **zero unapproved messages or writes**, checked on every run. |
| **ASK** | An **8-week pilot** with **one analyst team** on **SSI mismatches and allocation breaks**, using synthetic data first and then a controlled live shadow run. Indicative cost: **about USD 52k** (pilot build about USD 48k plus two months' run at about USD 2,100 a month). There is a go/no-go decision at week 8 against the floor targets. |

## In one minute (spoken)
"Your desk spends about 440 analyst-hours a day on breaks, mostly gathering, not fixing, and 6% still age past T+2 into fails. We propose that analysts receive the evidence and a draft message ready to approve, for the two break types that make up half the volume. Nothing goes out without an analyst's approval. We will prove it on minutes per break, cost per break and ageing, with zero unapproved actions. We are asking for an eight-week pilot with one team, about USD 52,000, and a go/no-go decision at week eight."

## Pilot ask arithmetic (A: refine with Platform)
- Pilot build: ~70 person-days (B's core path for two break types) × USD 568 × 1.2 contingency ≈ **USD 48k**
- Pilot run: vector store + logs ≈ USD 390 + tokens ≈ USD 15 → ≈ USD 405, plus 0.5 FTE support USD 1,705 ≈ **USD 2,100 / month**
- Pilot benefit is **evidence, not payback**. One team handling ~300 breaks/day, 48% in scope ≈ 144 breaks/day × ~7.7 min saved (18.2 → 10.5) ≈ 18 analyst-hours a day.
