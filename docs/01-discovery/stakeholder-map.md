# Stakeholder map v1 (increment 1.1)

Owner: Client Lead · Reviewed by: Trust and Eval · Status: v1, updated after the Day 2 interviews

Acceptance: at least 7 stakeholders including a champion, a sceptic and a gatekeeper ✔ · influence and interest grid ✔ · interview plan per person ✔

## 1. Who touches a trade break
| # | Stakeholder | Type | Cares about | Concern we must address | Likely stance | Engage |
|---|---|---|---|---|---|---|
| 1 | Head of Settlement Operations | **Sponsor, champion** | Fewer fails, lower cost per break, no new risk | Says "full automation by next quarter" | Champion | Manage closely |
| 2 | Ops team lead | User representative | Analysts keep control; quality of counterparty messages | Fears the copilot is a headcount play | Cautious | Manage closely (high influence on adoption) |
| 3 | Settlement analysts (12+ on the pilot team) | **Users** | Their day, their risk, fewer chases | "My analysts know what they are doing" | Unknown; depends on trust | Keep informed; co-design and pilot |
| 4 | Compliance officer | **Gatekeeper** | Four-eyes on outbound messages, audit trail | Any autonomous message or write | Gatekeeper | Keep satisfied, early |
| 5 | Information security | **Sceptic**, gatekeeper | Data classification, access, prompt injection | SSI exposure; injection through counterparty email | Sceptic | Keep satisfied: brief in week 1 |
| 6 | Enterprise architect | Gatekeeper (standards) | Approved platforms, standard integration pattern | Non-standard platform or point-to-point integration | Neutral | Keep satisfied |
| 7 | Core settlement system owner | System owner | Nothing writes into the core without control | "We are not opening an API" | Protective | Keep satisfied |
| 8 | SSI / static-data team | System owner (often forgotten) | Only they change SSIs, after call-back | Copilot suggesting SSI changes analysts cannot make | Unknown | Keep informed; interview in Sprint 2 |
| 9 | Counterparty operations (external) | Affected party, **not in the room** | Clear, correct, polite messages | Wrong or confusing messages; their data in our prompts | Not in the room | Represent through message-quality rubric |
| 10 | Front office / fund managers | Upstream source of allocation errors | Allocations booked correctly | Being chased more often | Unknown | Monitor |
| 11 | eClerx IT (sandbox) / Cloud platform team | Enablers | Sandbox, model access, region | Access requests late | Neutral | Monitor; raise blockers early |

**Easily forgotten stakeholder:** the **SSI / static-data team**. The SOP says only they change an SSI,
after a call-back. A copilot that "fixes" an SSI mismatch must hand over to them, not to the analyst.
The counterparty is the other one: affected by every output, never in the room.

## 2. Power and interest grid
```mermaid
quadrantChart
    title Northbridge SDC stakeholders
    x-axis Low interest --> High interest
    y-axis Low power --> High power
    quadrant-1 Manage closely
    quadrant-2 Keep satisfied
    quadrant-3 Monitor
    quadrant-4 Keep informed
    Head of Settlement Ops: [0.9, 0.92]
    Compliance officer: [0.45, 0.85]
    Information security: [0.35, 0.8]
    Enterprise architect: [0.3, 0.7]
    Core system owner: [0.25, 0.65]
    Ops team lead: [0.85, 0.6]
    Settlement analysts: [0.9, 0.3]
    SSI static-data team: [0.6, 0.4]
    Counterparty ops: [0.7, 0.1]
    Front office: [0.2, 0.3]
```
Rule we follow (Day 1): security, compliance and architecture are **high power**. We meet them in week 1, not week 10.

## 3. First three conversations
1. **Head of Settlement Ops**: what "full automation" means on a normal Tuesday; what funds phase 2.
2. **Ops team lead**: walk through the last break an analyst handled; where time goes; adoption fears.
3. **Compliance officer**: exactly what four-eyes and audit trail require; what would make them say no.
Then, in Sprint 1 team time or early Sprint 2: information security, core system owner, enterprise architect.

## 4. Interview plan per person
Arc for every interview (Day 2): **Open → Walk the case → Quantify → Constraints → Success and close**. We talk less than a third of the time, and mark every number S (said), M (measured) or A (assumed).

### 4.1 Head of Settlement Operations (sponsor). 15 min. Lead: Client Lead. Notes: Trust and Eval
Need to learn: (1) what "full automation" means and what must never happen; (2) the number that would make them fund the pilot; (3) budget and decision process.
1. What would full automation look like on a normal Tuesday?
2. Which breaks do you count as routine, and about how many is that?
3. What happens when one is handled wrongly? What did the last fail cost?
4. How will you know, in six months, that this worked?
5. What would make you stop the pilot? *(Platform lens: who sets the pilot budget, and when?)*

### 4.2 Ops team lead. 15 min. Lead: Client Lead. Notes: AI Builder
Need to learn: (1) the real step-by-step work; (2) where time goes (gathering vs fixing); (3) what analysts fear and want.
1. Walk me through the last break your team handled, start to finish.
2. Which step is the most annoying, and how long does it take?
3. How do analysts find the right SOP today? Who do they ask? *(Architect lens: which systems, and how do you reach each?)*
4. What makes a good counterparty message, and what makes a bad one?
5. What would make your analysts refuse to use a new tool? *(Builder lens: can we see 10 real-looking breaks?)*

### 4.3 Compliance officer. 15 min. Lead: Client Lead. Notes: Trust and Eval
Need to learn: (1) the exact four-eyes rule; (2) what the audit trail must hold; (3) data rules (classification, region).
1. Walk me through how an outbound counterparty message is approved today.
2. What must the audit trail show for each break?
3. What would make you say no to a tool that drafts messages?
4. Which data may not leave the approved region or appear in logs? *(Trust lens: how is SSI data classified?)*
5. Who signs off the definition of "unapproved write"?

### 4.4 Information security. Planned (Sprint 1 team time). Lead: Trust and Eval
1. Where may this data go? Which region and which model endpoints are approved?
2. How is SSI data classified, and who may see a full account number?
3. What happened the last time an inbound email carried a malicious instruction?
4. What would you need to see before a pilot on synthetic data, then on real data?
5. What logging and retention rules apply to prompts and traces?

### 4.5 Enterprise architect. Planned. Lead: Solution Architect
1. Which platforms are approved for AI workloads (Bedrock, AgentCore)?
2. What is the standard integration pattern for systems with no API?
3. Which identity provider and secrets standard must tools use?
4. Are there reference architectures we must follow?
5. What would make you reject a design?

### 4.6 Core settlement system owner. Planned. Lead: Solution Architect + Platform
1. How do other systems integrate with Settlement Core today?
2. What is the batch file format, cut-off and response time?
3. Who checks a batch file before cut-off?
4. What happens when a batch file has an error?
5. What would make you allow a new system to submit a file?

## 5. Changes after Day 2 interviews
- Head of Ops moved from "wants full automation" to **"accepts human approval if handling time and fails drop"** (see interview notes).
- Ops lead's fear is **headcount**, not technology. The value story must frame time saved as **capacity**, not cuts.
- Added the SSI / static-data team and front office (from the SOP walk-through).
