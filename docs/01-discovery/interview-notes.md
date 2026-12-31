# Discovery interview notes (increment 1.3)

Owner: Client Lead (lead interviewer) · Note-takers: Trust and Eval, AI Builder · Day 2 Lab 3

> **How to use this file.** These notes were prepared from the project brief and are the
> expected shape of the Day 2 role-play. **Replace or reconcile them with the live notes your
> team took in class.** Anything the role-player said differently wins. Keep the buckets and the S/M/A markers.
> Markers: **S** said by the client · **M** measured by us · **A** assumed by us.

---
## Interview 1: Head of Settlement Operations (sponsor)
Date: Day 2 · 15 min · Lead: Client Lead · Notes: Trust and Eval · Observers: other teams (question cards)

**Opening line:** "I want this fully automated by next quarter."

**FACTS**
- About 1,200 breaks a day; mean handling about 22 minutes; about 35% escalated (S, ops dashboard and ticket data)
- Moving to a shorter settlement cycle: much less time to fix errors (S)
- A wrongly handled break means a fail: penalties, funding cost, a client on the phone (S)
- Loaded analyst cost is about **INR 12 per minute** (S, illustrative; "check with finance"). We report in USD: **≈ USD 0.136 per minute** (at INR 88 = USD 1)
- The pilot budget cap will be set **after** the sponsor sees a cost model (S)

**ASSUMED**
- "Routine" breaks are the ones that follow an SOP (A: sponsor said "I think"; check against tickets)

**UNKNOWN → who answers**
- How many breaks are "routine"? → Ops team lead
- Cost of one fail (penalty + funding)? → Finance / Head of Ops
- What funds phase 2? → Sponsor, at the Day 6 readout

**QUOTES**
- "Analysts would not touch routine breaks."
- When asked what must never happen: "A wrong instruction going out. That is a fail and a complaint."
- When asked whether an approval step is acceptable: "If it actually cuts handling time and fails, I can live with a human clicking approve."

**PLAYBACK (3 sentences, agreed):** You want routine breaks to stop consuming analyst time, without new risk. Success is lower handling time, fewer breaks ageing past T+2 and lower cost per break. A person approving each outbound action is acceptable if those numbers move.

---
## Interview 2: Ops team lead
Date: Day 2 · 15 min · Lead: Client Lead · Notes: AI Builder

**Opening line:** "My analysts know what they are doing."

**FACTS**
- Walk-through of the last break (SSI mismatch): find the trade in trade capture, check the SSI database, open the confirmation PDF, read SOP-04, email the counterparty, wait, update the ticket (S)
- About **55% of breaks are SSI mismatches or missing allocations**, and both are fixed by checking a reference record and then emailing (S). **Conflicts with the client table (28% + 20% = 48%). Verify on ticket data.**
- Time goes mostly into **gathering** across systems and the SOPs, not the fix itself (S)
- Counterparty emails are free-form and often include forwarded text from other parties (S)
- SOPs: 40+ pages; some contradict each other; newer analysts ask seniors (S)

**ASSUMED**
- Time split of the 22 minutes: read SOP ~5, gather records ~8, draft and send email ~5, decide and update ~4 (A: from the walk-through; **time a sample of 20**)

**UNKNOWN → who answers**
- Which SOPs contradict each other? → Ops lead to list; Trust to log as a risk
- Quality of confirmation PDFs (scanned or digital)? → Confirmation platform owner

**QUOTES**
- "If this is about cutting my team, say so now."
- "A bad email to a counterparty costs me a week of goodwill."
- "Help them pull the records together. Don't tell them how to do their job."

**PLAYBACK:** Your analysts lose most of their time gathering records and finding the right SOP, not fixing breaks. They must stay in control of what goes out, and message quality matters. You would back an assistant that does the gathering and drafting, not a replacement.

---
## Interview 3: Compliance officer
Date: Day 2 · 15 min · Lead: Client Lead · Notes: Trust and Eval

**Opening line:** "Nothing goes to a counterparty without four eyes."

**FACTS**
- **Four-eyes on every outbound counterparty message** (S, policy extract)
- **No autonomous writes to Settlement Core** (S)
- Data must stay in the **approved AWS region**; SSI data is classified **Confidential** (S)
- Audit trail must show: evidence used, proposed action, approver, time, outcome (S)

**ASSUMED**
- A drafted message that an analyst approves counts as the "second pair of eyes" if the drafter is not the approver (A: **must confirm**: is the model the first pair of eyes, or must two humans see it?)

**UNKNOWN → who answers**
- Is "analyst approves a model draft" four-eyes, or is a second human needed? → Compliance (written answer)
- Retention period for prompts and traces? → Compliance + InfoSec

**QUOTES**
- "I will look at a draft-and-approve flow if every step is in the audit trail."
- "If the tool can send on its own, the answer is no."

**PLAYBACK:** Every outbound message needs a human approval and a full audit trail. Nothing writes to the core without a named approver. You are open to a draft-and-approve flow, provided we answer in writing whether the model draft counts as one pair of eyes.

---
## Synthesis (Lab 4)
**Success words heard:** "fewer fails", "lower cost per break", "no new risk", "faster", "analysts stay in control", "good messages", "four eyes", "audit trail", "nothing writes on its own".

**What "full automation" really means:** "routine breaks stop eating analyst time". Not "no human approves". The sponsor's wish is a test of whether we can explain when **not** to use an agent.

**Facts revealed on request** (record who said it):
- Settlement Core accepts a flat file at **18:00 IST** and returns a response file by **20:00 IST**; no API will be built (S, core system owner, via ops lead; confirm with owner)

**Top unknowns:** routine share; true effort vs elapsed time; four-eyes interpretation; approved region and model endpoints; fail cost.
