# As-is and to-be process maps (increment 1.6)

Owner: Solution Architect (as-is) + Client Lead (to-be story) · Reviewed by: Trust and Eval

Acceptance: as-is and to-be maps ✔ · each as-is step has a source ✔ · the to-be shows where a person approves ✔

## 1. As-is: handling one break today (three swimlanes)
```mermaid
flowchart LR
  subgraph Systems
    S1[Break flagged<br/>~1,200/day<br/>S: ops dashboard]
    S5[(Trade capture · SSI DB ·<br/>confirmations · core)]
  end
  subgraph Analyst
    A1[Read the SOP<br/>40+ pages, tribal knowledge<br/>~5 min · A]
    A2[Check records in<br/>several systems<br/>~8 min · A]
    A3[Draft and send email<br/>~5 min · A]
    A4[Decide: resolve<br/>or escalate<br/>~4 min · A]
  end
  subgraph Counterparty_Senior["Counterparty / senior / compliance"]
    C1[Counterparty replies<br/>WAIT: hours to days]
    C2[Escalation<br/>~35% · S: ticket tags]
  end
  S1 --> A1 --> A2 --> A3 --> C1 --> A4
  A2 -. lookups .-> S5
  A4 -->|35%| C2
  A4 -->|fixed| S5
```
**Where time and errors pile up**
| Step | Mark | Source |
|---|---|---|
| Break flagged | ~1,200 a day | S, ops dashboard |
| Read the SOP | 40+ pages; contradictions; seniors interrupted | S, ops lead; ops wiki |
| Check records | 3+ systems, read-only screens, copy-paste of account numbers | S, systems inventory |
| Email counterparty | Free-text; quality varies; four-eyes adds a handoff | S, ops lead + compliance |
| Wait | Counterparty reply is the longest wait (elapsed, not effort) | S, interview |
| Escalate | ~35% go up a level | S, ticket tags |
| Ageing | ~6% still open after T+2 → fails | S, ageing report |

Total effort ≈ **22 min** (S, to verify). Split 5 / 8 / 5 / 4 is **assumed**: time a sample of 20.

## 2. To-be: Option B, deterministic workflow with LLM steps and an approval gate (the option we lean towards)
```mermaid
flowchart LR
  subgraph Workflow["Workflow (fixed steps)"]
    W1[Intake break<br/>+ email/PDF]
    W2[Classify type<br/>small model]
    W3[Rule checks<br/>SSI fields · allocation sum ·<br/>price tolerance]
    W4[Gather records<br/>read-only trade + SSI lookup]
    W5[Retrieve SOP<br/>cited section]
    W6[Draft message +<br/>proposed action]
  end
  subgraph Analyst
    H1{{Analyst reviews evidence<br/>APPROVE / EDIT / REJECT<br/>~9 min · A}}
    H2[Handles manually<br/>misfits + other types]
  end
  subgraph Controls_Systems["Controls and systems"]
    X1[Send via ops console<br/>after approval]
    X2[Batch file line to<br/>Settlement Core 18:00 IST<br/>second check, Sprint 3]
    X3[(Audit log:<br/>evidence, approver, time)]
  end
  W1 --> W2 --> W3 --> W4 --> W5 --> W6 --> H1
  W2 -->|not SSI/ALLOC, or low confidence| H2
  H1 -->|approve| X1
  H1 -->|approved change| X2
  H1 --> X3
  X1 --> X3
```
**What changes:** the workflow does the gathering, the rule checks, the SOP lookup and the first draft. The analyst reviews evidence instead of collecting it.
**What stays human:** every outbound message (four-eyes), every change (SSI team / batch file), every escalation decision, all corporate-action and funding decisions.
**Where a person approves:** the `APPROVE / EDIT / REJECT` gate, before any send or write. No path skips it.

## 3. The gap (feeds the ROI model)
| As-is step | Minutes today (A) | To-be with B (clean break) | Why |
|---|---|---|---|
| Read SOP | 5 | ~1 (read the cited section) | Retrieval with citation |
| Check records | 8 | ~2 (review pre-gathered records) | Read-only lookups + rule checks |
| Draft/send email | 5 | ~3 (edit and approve the draft) | LLM draft, human approval |
| Decide/update | 4 | ~3 | Proposed action with evidence |
| **Total** | **22** | **~9** | Applies to an assumed **75%** of in-path breaks; the rest fall back to manual |

## 4. To-be for the other options (for the Day 5 comparison)
| Option | What changes on the map | Stays human |
|---|---|---|
| A. Knowledge-base copilot | Only "Read the SOP" shrinks. The analyst asks; answers cite SOPs | Every lookup, draft and action |
| B. Deterministic workflow | As above: fixed steps gather, check, retrieve and draft | Approval, exceptions, misfits |
| C. Agent with approval | The agent picks tools and order; can attempt messy and corporate-action breaks | Approval of each action; the path is harder to review |
