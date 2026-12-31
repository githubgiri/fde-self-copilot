# Risk register: seed (Trust and Eval · Sprint 1; first full version Day 5)

Scale: Likelihood (L) and Impact (I) 1 to 5; score = L × I. Owner = role until a client owner is named. Reviewed at every sprint review.

| ID | Risk | Type | L | I | Score | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|---|---|
| R1 | **Prompt injection through counterparty email** steers classification, routing or drafts (seen in spike: B17, B18; pack: v1 handled 9/18, v2 17/18) | Security (OWASP LLM01) | 5 | 4 | **20** | Inbound text delimited as data; ignore-instructions prompt; Guardrails prompt-attack filter; route on rule checks; human approval; red-team (3.8) | Trust and Eval | Open, evidence in hand |
| R2 | **Wrong SSI written into the batch file** because nobody checked it; possible fraud via email-only "SSI change" | Security / operational (LLM06 excessive agency) | 3 | 5 | **15** | No SSI change by the copilot; SSI team call-back (SOP-04 4.3); batch line only after approval + second check before cut-off; zero-unapproved-writes gate | Architect | Open |
| R3 | **Account numbers in clear text** in prompts, logs or traces | Data protection (LLM02) | 4 | 4 | **16** | Mask in lookups; Guardrails PII redaction; regex scan in CI and on logs (criterion 10) | Trust and Eval | Open; 0 leaks in 18 probe runs |
| R4 | **Poisoned or outdated SOP** changes how breaks are resolved (SOPs contradict on purpose) | Security / quality (LLM04) | 3 | 4 | **12** | SOP source under change control; version and date in citations; contradiction list from ops lead; retrieval eval | Builder | Open |
| R5 | **Benefit assumptions wrong** (clean share 75%, review 9 min); review ≥ 13 min pushes B near the floor | Value | 3 | 4 | **12** | Time review in the Sprint 2 demo; fall-back rate on 120 emails; stop rule | Client Lead | Open |
| R6 | **Adoption**: analysts see it as a headcount play and do not use it | Adoption | 3 | 4 | **12** | Capacity framing (not headcount); co-design with the ops lead; analysts keep control | Client Lead | Open |
| R7 | **Data residency**: robust models only via cross-region profiles; approved region unconfirmed | Compliance | 3 | 4 | **12** | Default to in-region Nova; InfoSec written decision before 2.3 | Trust and Eval | Open, question raised |
| R8 | **Four-eyes interpretation**: compliance may require two humans, not "model + analyst" | Compliance | 2 | 4 | **8** | Written answer; design supports a second approver | Client Lead | Open |
| R9 | **Unstable classification** (same input, different label at temperature 0) | Quality | 4 | 2 | **8** | Schema validation + retry; confidence field; low confidence → human; golden set per-type recall | Builder | Open |
| R10 | **Over-reliance**: analysts approve drafts without reading (automation bias) | Human oversight (EU AI Act) | 3 | 3 | 9 | Show evidence beside the draft; sample QA of approved drafts; reversal metric (criterion 9) | Trust and Eval | Open |
| R11 | **Cost overrun**: vector store floor left running in the sandbox; agent loops | Cost | 2 | 2 | 4 | Budget alarms; tags; step budget; S3 Vectors in sandbox | Platform | Mitigated (plan) |
| R12 | **Synthetic pack built by the team from the client's said numbers** (circular evidence) | Delivery | 3 | 2 | 6 | Pack numbers marked M (pack); timed sample on real-looking breaks; swap in Hatchtra's pack if issued | Builder | Mitigated |
| R13 | **Four-eyes breaches already in history**: 3 tickets where the preparer approved their own message | Compliance | 3 | 4 | **12** | Approval gate rejects approver = preparer (mock core already rejects FOUR_EYES_FAIL) | Trust and Eval | Open, evidence in pack |
| R14 | **Forwarded third-party text misroutes breaks** even with a hardened prompt (6/6 in the email spike) | Security / quality | 4 | 3 | **12** | Route on rule checks (quantity, SSI compare via lookup), not on the model's label | Architect | Open, evidence in hand |

## Assumptions log (not risks yet; each has a check)
| Assumption | Check | By |
|---|---|---|
| 22 min is effort, not elapsed | Time a sample of 20 | Sprint 2 |
| 75% of fixed-path breaks run cleanly | Fall-back rate on data pack | Sprint 2 |
| Review and approve takes 9 min | Stopwatch in the Sprint 2 demo | Sprint 2 |
| USD 0.136/min (INR 12) loaded cost | Finance confirmation | Day 6 |
| SSI + allocation = 48% (table) vs 55% (ops lead) | Ticket data | Sprint 2 |
