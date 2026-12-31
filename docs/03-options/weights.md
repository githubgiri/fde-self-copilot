# Criteria weights (Day 5 Lab 1). LOCKED before scoring

Owner: Solution Architect (facilitates) · Agreed by: whole team · Locked: Day 5, before Lab 3

## Where the weights come from: the three stakeholders we interviewed (trainer's method: ask each, then average)
Each stakeholder was asked to split 100 points across the five criteria (role-play; **replace with what your role-players said**).
| Stakeholder | Fit | Cost | Feasibility | Adoption | Security | What they said |
|---|---|---|---|---|---|---|
| Head of Settlement Ops (sponsor) | 40 | 25 | 10 | 15 | 10 | "Fewer fails, lower cost per break. Feasibility is your problem." |
| Ops team lead | 30 | 5 | 15 | 30 | 20 | "If my analysts won't use it, nothing else matters." |
| Compliance officer | 20 | 15 | 20 | 0 | 45 | "Four eyes and an audit trail, or it doesn't go live." |
| **Average = agreed weights** | **30** | **15** | **15** | **15** | **25** | |

Rule: weights come from **the client's priorities**, not ours. Changing them after seeing totals is steering. Other weight sets are tested openly in the sensitivity table.

| Criterion | Weight | Reason (from the client's words and our evidence) |
|---|---|---|
| **Fit** | **30** | The sponsor funds outcomes: minutes per break, cost per break, fails (success criteria 1 to 3). An option that does not move them is not worth piloting at any price |
| **Security** | **25** | Raised from the deck's 15. Compliance is a gatekeeper ("nothing goes out without four eyes"), InfoSec is a sceptic (SSI is Confidential; injection through email), and the sponsor said "**no new risk**". Our spike showed injection works on every model tried |
| **Cost** | **15** | Lowered from the deck's 20. Measured token cost is under one US cent per break for A and B, against USD 3.00 of analyst time. Cost matters, but it does not separate options much unless build effort differs a lot |
| **Feasibility** | **15** | The program gives us the tools and mentor help; the hard limits are known (core system batch only, approved services) |
| **Adoption** | **15** | The ops lead's fear of a headcount play, and analysts' "we know what we are doing", can sink any option. Equal weight to feasibility |
| **Total** | **100** | |

## Solo weights posted before agreement (Lab 1)
| Role hat (solo) | Fit | Cost | Feas. | Adopt. | Sec. | Main argument |
|---|---|---|---|---|---|---|
| Client Lead | 35 | 15 | 10 | 20 | 20 | Sponsor and ops lead care most about outcome and adoption |
| Solution Architect | 30 | 15 | 20 | 10 | 25 | Legacy integration makes feasibility matter |
| AI Builder | 30 | 10 | 20 | 15 | 25 | Spike: tokens are cheap; injection is real |
| Platform and DevOps | 25 | 25 | 20 | 10 | 20 | Run cost and support load |
| Trust and Eval | 25 | 10 | 15 | 15 | 35 | Compliance gate; confidential SSI |
| **Agreed** | **30** | **15** | **15** | **15** | **25** | Biggest difference was security (20 to 35); settled at 25 because compliance and InfoSec can each stop the pilot |

*(Solo project: each row is the weighting I set while wearing that role's hat, before comparing them. The agreed set is the stakeholders' average above.)*
