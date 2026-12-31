# Role log: Sprint 1 · Trust and Eval (Giri Prasath Velumani)
*Draft. Personalise before the gate.*

**Owned:** success criteria into eval metrics (`docs/06-eval/eval-metrics.md`), data sensitivity inventory, risk register seed, the ROI v1 sensitivity line (Day 3), cost per break in the criteria sheet (Day 4), security evidence for the options (Day 5). Note-taker in interviews 1 and 3.

**Decided, and why**
1. **Unapproved writes or sends = 0 is a hard gate, not a target.** One breach stops the release (Day 2: a gate is not a rate).
2. **Per-type recall ≥ 80% alongside overall accuracy.** Rare types (corporate action, 9%) hide in averages (Day 2 accuracy trap).
3. **Account numbers in logs = 0 is its own criterion**, because SSI is Confidential and the brief names it as a threat seed.
4. **Cost per break target USD 2.00 (floor USD 2.50)**, from the baseline USD 3.00 at the sponsor's loaded cost.
5. **Injection is the top risk (R1, score 20)**, based on spike evidence rather than theory.

**Merged:** `docs/05-security/*`, `docs/06-eval/eval-metrics.md`, `docs/03-options/security-evidence.md`, criteria sheet edits (reviewed by Client Lead and Builder).

**Would change:** I would ask InfoSec for the approved region and the cross-region inference policy in week 1. It now affects the model choice for option C.

**My five-line pick:** B · zero unapproved writes by construction, not by model behaviour · state machine = audit trail · risk: injection steers routing · C only after an in-region robust model passes our red-team.

## Handover note → Sprint 2 (self-handover: notes for when I next wear the Trust and Eval hat)
- **Open:** region/cross-region decision; compliance on four-eyes; log retention period.
- **Decisions:** criteria 8 and 10 are gates; rubric v0 for messages.
- **Watch:** your Sprint 2 deliverables are the **retrieval baseline** (golden Q&A v0, 20 questions: hit rate and answer quality) and **early guardrail requirements** (start from security-evidence.md section 5).
