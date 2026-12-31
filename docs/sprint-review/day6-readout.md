# Day 6: Sprint 1 review, 10-minute client readout (increment 1.9)

Audience: role-played **Head of Settlement Operations** (sponsor); mentor checks the gate.
Rule: **lead with the answer.** Client's numbers first. No model names unless asked.

## Running order (10 minutes)
| Min | Speaker (role) | Beat | Say | Show |
|---|---|---|---|---|
| 0:00 to 0:45 | Client Lead | **Answer first** | "We recommend an 8-week pilot of a workflow copilot on SSI and allocation breaks, with an analyst approving every message and change. On those breaks it takes handling from about 18 to about 10.5 minutes. Across the whole desk this phase gets to about 16 minutes. Reaching 12 needs a second phase for corporate actions." | Value narrative |
| 0:45 to 2:00 | Client Lead | **Today and cost** | 1,200 breaks/day × 22 min ≈ 440 analyst-hours; 6% open after T+2 become fails; USD 3.00 per break. "These are your numbers; we have marked which we still need to verify." | Problem statement |
| 2:00 to 3:15 | Trust and Eval | **How we will know** | Minutes 22 → ≤ 12 (floor 16) · cost per break USD 3.00 → ≤ 2.00 · T+2 6% → ≤ 4% · triage ≥ 92% · **zero unapproved sends or writes, checked on every run**. Stop rule: floor missed twice → we stop | Success criteria |
| 3:15 to 5:15 | Architect | **Options and choice** | Three options, five criteria, weights from your priorities (security 25). Before the ticket data: B 4.00, A 3.80, C 2.90. After it: **A 3.80 and B 3.70, a tie**. "What separates them: the knowledge base misses your 16-minute floor, and on the pilot slice it saves 13% against B's 42%. The agent matches B on the slice at twice the cost." | Matrix + sensitivity |
| 5:15 to 6:30 | AI Builder | **Evidence** | A small model classified 19 of 20 test breaks for a fraction of a cent. Injected email text fooled every model we tried, which is why nothing is automatic and routing relies on rule checks | Spike log |
| 6:30 to 7:45 | Platform | **Cost** | Build ≈ USD 75k; run ≈ USD 2,200 a month, mostly the vector store and support; tokens ≈ USD 0.0034 per break. Payback ≈ 3.5 months desk-wide; the risk is review time (13 min would miss the floor) | Cost model, ROI |
| 7:45 to 8:45 | Trust and Eval | **Risks and what it does not do** | Does not send, write or change SSIs on its own; no corporate actions or funding decisions. Top risks: injection, wrong SSI in the batch file, account numbers in logs, unmeasured review time | Risk register |
| 8:45 to 10:00 | Client Lead | **Ask and decision** | "8 weeks, one team, about USD 52k, go/no-go at week 8 against the floor and zero unapproved actions. Can you confirm the weights, and set the pilot budget cap?" | Value case |

## Objection handling (prepare one owner per objection)
| Sponsor says | Owner | Answer (evidence-led, not defensive) |
|---|---|---|
| "I asked for full automation." | Client Lead | "Compliance requires four-eyes on outbound messages and no autonomous writes, and the core takes batch files only. We automate where the 22 minutes go, gathering and drafting. The approval click stays. That is how SSI and allocation breaks drop from about 18 to about 10.5 minutes without new risk." |
| "Why not the agent? Everyone is doing agents." | Architect | "On the pilot slice it did no better than the workflow (10.8 vs 10.5 minutes), cost nearly twice as much in year one, and was easier to mislead with injected email text. Four of six break types follow a fixed path. Its real case is corporate actions, 50 minutes each and 21% of your effort, so we propose it as phase 2, behind the same approval gate." |
| "Is this going to cut my team?" (ops lead) | Client Lead | "No. It releases about 180 hours a day of capacity, which the shorter settlement cycle needs. We will measure ageing and escalations, not headcount." |
| "How sure are you about these minutes?" | Trust and Eval | "Not sure yet. Your ticket data already corrected us once: SSI and allocation breaks take about 18 minutes, not 22, so we measure the pilot against 18. The rest rests on two assumptions, 75% clean and 9-minute review. If review takes 13 minutes we miss the floor. The pilot measures exactly this, and the stop rule protects you." |
| "Where does our data go?" (InfoSec) | Trust and Eval | "Synthetic data only in the pilot build. Models stay in the approved region by default. Account numbers are masked before any model sees them and never logged in full. We have asked you to confirm the region." |
| "What does it cost per month?" | Platform | "About USD 2,200: around USD 490 cloud, mostly the search index, plus half an engineer for support. The model calls are about a third of a cent a break." |
| "Can it write to the core?" | Architect | "Only as a batch-file line an analyst approved, checked again before the 18:00 cut-off. That is the integration pattern other systems already use." |

## Gate checklist (mentor checks)
- [ ] Stakeholder map and problem statement with measurable success criteria **accepted by the client role-player**
- [ ] Options matrix with cost and value rationale complete; preferred option recommended; honest about trade-offs
- [ ] Every member has a Sprint 1 role log
- [ ] Success criteria are measurable (baseline, target, method, owner, date)

## Rehearsal tips
- One run-through with a stopwatch. Cut anything that pushes past 10:00.
- Whoever presents a slide answers its questions. Others add one line at most.
- Say "we assumed" and "we measured" out loud. Mentors reward honest numbers.
