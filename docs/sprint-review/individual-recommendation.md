# Individual solution design and trade-off assessment (Day 6, Lab A · increment 1.9)

Author: **Giri Prasath Velumani** (solo project) · Written alone, from the evidence in this repo · About two pages

**Context:** Northbridge settlement desk: about 1,200 breaks a day, about 22 minutes each, about 35% escalated, 6% still open after T+2.

## 1. Preferred option, and why
**Option B: a deterministic workflow on Amazon Bedrock Flows with an analyst approval gate, piloted on SSI mismatches and allocation breaks.**
- It is the cheapest option that meets the sponsor's floor. On the pilot slice, effort falls from **18.2 to 10.5 minutes per break (−42%)**. The agent reaches 10.8 at about twice the year-1 cost, and the knowledge base misses the 16-minute floor. ([ROI v1.1](../02-value/roi-model-v1.md), [matrix](../03-options/options-matrix.md))
- The work has a fixed path: 4 of 6 break types (80% of volume) are lookup → compare → draft. Rules handle the comparisons, and the model only reads text and drafts. ([pain-point log](../01-discovery/pain-point-log.md))
- It is what every gatekeeper said they would accept: draft-and-approve with an audit trail (compliance), "assistant, not replacement" (ops lead), and a batch file at cut-off (core owner). ([interview notes](../01-discovery/interview-notes.md))

## 2. The parts, by spectrum rung
| Part | Rung | Service |
|---|---|---|
| SOP knowledge base with citations | 2 · managed | Bedrock Knowledge Bases (S3 Vectors) |
| Classify, extract, answer, draft | 3 · workflow with LLM steps | Bedrock Flows prompt nodes (Nova Micro, Nova Pro) |
| Lookups and rule checks | 3 · workflow | Flows Lambda node (trade + SSI, read-only, masked) |
| Approval wait and end-of-day batch | 3 · workflow | Step Functions (callback token) + EventBridge 17:30 schedule |
| Batch writer to Settlement Core | 5 · custom | Lambda writing the batch file to the S3 drop folder |
| Safety | 2 · managed | Bedrock Guardrails (prompt attack, PII) |
Full map: [reference-map.md](../04-architecture/reference-map.md).

## 3. My top three trade-offs
1. **Predictability over flexibility.** A fixed path cannot handle messy, multi-system breaks. They fall back to the analyst, assumed 25% of in-path breaks. I accept that for auditability.
2. **Slice over desk.** Desk-wide, B reaches only ~15.7 minutes, because corporate actions (21% of effort) stay manual. The 12-minute target needs phase 2.
3. **Managed services over control.** Flows and KB are quick to build, but give less control than custom code (Flows has no human-pause node, so approval runs through Step Functions).

## 4. Cost in brief
- **Tokens:** about **$0.003 per break, $88 a month** at full desk volume ([token model](../03-options/README.md)).
- **Fixed floors:** the vector store dominates cloud cost: OpenSearch Serverless ~$350/month, or ~$5/month on S3 Vectors.
- **Build vs run:** build about $75k (110 person-days + 20%). Run about $2.2k a month including half an engineer. Payback about 3.5 months on capacity value ([cost model](../03-options/cost-model.md)).

## 5. Risks and the controls I would add
| Risk | Control |
|---|---|
| Prompt injection through counterparty email (fooled every model in the spike) | Email fenced as untrusted data (v2 prompt: 17/18), Guardrails prompt-attack filter, **routing by rule checks, not the model's label** |
| Wrong SSI written into the batch file | No SSI changes by the copilot; batch line only after named approval; second check before 18:00; the mock core rejects approver = preparer |
| Account numbers in logs | Lookups return masked values; regex gate in CI and on logs |
| Review takes longer than 9 minutes | Timed in the Sprint 2 demo; stop rule if the floor is missed twice |

## 6. When I would choose differently
- **A priority changes:** if the sponsor weights cost or security above fit, start with A, the knowledge base (it is B's first building block).
- **A fact changes:** if review takes 13+ minutes, or only 50% of breaks run cleanly, B nears the floor, so re-score.
- **A constraint changes:** if an in-region model proves robust to injection, add a Bedrock Agent for corporate actions only, behind the same approval gate.
