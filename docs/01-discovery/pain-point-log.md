# Pain-point log and "is it an agent?" screen (increment 1.2)

Owner: Client Lead + Solution Architect · Reviewed by: AI Builder

Acceptance: every pain point tagged rule, RPA, workflow, RAG or agent with one line of why ✔ · at least 2 explicitly rejected as agent candidates ✔ (we reject 8 of 11)

The ladder (Day 1): **Rules → RPA → Workflow → LLM step → Agent**. Pick the lowest rung that works. Each rung up costs more and is harder to test.

## 1. Pain points
| # | Pain point | Evidence | Size | Tag | Why this rung | Agent candidate? |
|---|---|---|---|---|---|---|
| P1 | Finding the right SOP section among 40+ pages; contradictions between SOPs | Ops lead interview (S) | ~5 of 22 min per break (A) | **RAG** | Language lookup over documents; answers must cite section | No. Retrieval, no actions |
| P2 | Gathering the trade, SSI and confirmation from several systems | Ops lead walk-through (S) | ~8 of 22 min (A) | **Workflow** (fixed lookups) | Known systems and known order per break type | No. The path is known in advance |
| P3 | Comparing SSI fields (account, BIC, place of settlement) | SOP-04 4.2 | 28% of breaks (S) | **Rule** | Field-by-field comparison of structured data | **Rejected:** structured input, fixed logic |
| P4 | Allocation does not sum to the block | SOP-05 5.2 | 20% (S) | **Rule** | Arithmetic; "no judgement is needed" (SOP) | **Rejected:** deterministic |
| P5 | Price or quantity differs from confirmation | Client table | 17% (S) | **Rule + LLM explanation** | Tolerance check is a rule; an LLM can explain the difference for the analyst | **Rejected** |
| P6 | Chasing counterparties who have not affirmed | Client table | 15% (S) | **RPA / workflow chase** | Repetitive, timed follow-ups | **Rejected:** repetitive, fixed path |
| P7 | Drafting a clear, polite counterparty message | Ops lead: "a bad email costs a week of goodwill" (S) | ~5 of 22 min (A) | **LLM step in a workflow** | Language generation; human approves (four-eyes) | No. One language step, not a varying path |
| P8 | Reading free-text counterparty replies, often with forwarded text | Ops lead (S) | Most SSI/unmatched breaks (A) | **LLM step** (extract + classify) | Varied language into fixed fields | No. Bounded extraction; treat as untrusted input |
| P9 | Corporate-action impact: reading notices, working out entitlements | Client table; SOP gap | 9% (S) | **RAG-heavy agent** (later) | Path varies case by case; reads notices; several sources | **Yes, but not in the pilot** |
| P10 | Insufficient securities: decide to borrow, fund or let fail | Client table | 11% (S) | **Deterministic alert + human decision** | Funding and borrow decisions are human and costly if wrong | **Rejected:** costly errors, human-owned decision |
| P11 | Writing the corrected instruction into Settlement Core | Core owner: no API; batch 18:00 IST (S) | Every resolved break | **Workflow (batch file) + human approval** | Batch file at cut-off is the standard pattern; writes need control | **Rejected:** excessive agency on a write |

## 2. The six break types on the ladder (Day 1 exercise / Day 4 Try it 1)
| Break type | Share | Input | Path | Lowest rung that works | Note |
|---|---|---|---|---|---|
| SSI mismatch | 28% | Structured SSI + free-text email | Fixed | **Workflow with an LLM drafting step, human approval** | Lookup is deterministic; LLM only reads the email and drafts the message |
| Missing or wrong allocation | 20% | Structured | Fixed | **Rule**, plus an LLM draft of the chase | Placed lower than we first thought: we first said "workflow" |
| Price or quantity mismatch | 17% | Structured | Fixed | **Rule + LLM explanation** | Tolerance rule; explanation helps the analyst |
| Unmatched confirmation | 15% | Status field | Fixed, timed | **RPA or workflow chase** | Repetitive follow-up |
| Corporate-action impact | 9% | Free-text notices | Varies | **RAG-heavy agent** | The only real agent candidate; out of pilot scope |
| Insufficient securities | 11% | Positions | Fixed alert, human decision | **Deterministic alert, human decides** | Funding and borrow are human calls |

**Placement we are least sure of:** *unmatched confirmation*. If counterparty replies are long free text, it may need an LLM reading step, not just RPA. Check on the 120 sample emails in the data pack.

## 3. What this tells the design
- 4 of the 6 break types (80% of volume) have a **fixed path**. That argues for a workflow, not an agent.
- Language is needed in **three bounded places**: SOP answers (RAG), reading emails (extract), drafting messages.
- The one case for an agent (corporate actions, 9%) is small and the riskiest to automate. Defer it.
- The sponsor's "full automation" cannot apply to P10 and P11. Those stay human by policy.
