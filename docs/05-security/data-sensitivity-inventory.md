# Data sensitivity inventory (Trust and Eval · Sprint 1)

Rule (client): data stays in the **approved AWS region**; SSI data is **Confidential**; no real client data in the sandbox.

| Data item | Where it lives | Class | Personal / PII-like? | Who may see it | Allowed in prompts? | Allowed in logs / traces? | Control |
|---|---|---|---|---|---|---|---|
| SSI records (custodian, account number, BIC, place of settlement) | SSI database | **Confidential** | Yes, PII-like account numbers | Analysts, SSI team | **Masked only** (last 4 characters) | **Never in full** | Mask in the MCP lookup; regex scan of logs (criterion 10); KMS on stores (Sprint 3) |
| Booked trades (ISIN, qty, price, counterparty ID, client sub-accounts) | Trade capture | Internal (client-identifying) | Client identifiers | Ops, front office | Yes, minimum fields | IDs only | Least-privilege read-only tool |
| Counterparty confirmations (PDF) | Confirmation platform → S3 | Confidential (SSI inside) | Yes | Ops | Extracted fields, masked | No raw text | Textract/Bedrock extraction; mask before model |
| Counterparty emails | S3 (pack) / shared mailboxes | Confidential, **untrusted** | Names, emails, account numbers; **may contain injection** | Ops | Delimited as data; masked | Metadata only | Guardrails prompt-attack filter; "data not instructions" |
| SOPs and runbooks | Ops wiki → S3 → KB | Internal | No | All ops staff | Yes | Doc + section IDs | Source under change control (poisoning risk) |
| Policy extracts (four-eyes, settlement cycle) | Compliance | Internal | No | All ops | Yes | Yes | — |
| Break tickets and resolution notes | Ticketing | Internal; may contain pasted account numbers | Possibly | Ops | Masked | IDs only | Mask on ingest for the golden set |
| Batch file to Settlement Core | S3 drop folder | **Confidential** | Yes | Core owner, approvers | n/a (not model-generated content) | Never in full | Deterministic writer; second check before cut-off; KMS |
| Model prompts, outputs, traces | CloudWatch / Langfuse (Sprint 4) | Inherits the highest class inside | Possibly | Team, auditors | — | Masked | Retention period: **ask compliance** |
| Analyst identities and approvals | Audit log | Internal | Staff identity | Compliance, auditors | No | Yes (needed for the audit trail) | Immutable log |

## Region and model endpoints
- Sandbox region: `us-east-1`. **Approved region for Northbridge: not yet confirmed** (likely an India region, given IST and INR reporting; we present in USD).
- In-region model IDs (`amazon.nova-*`) keep inference in the region. `us.` / `global.` inference profiles **can process in other regions**, so they are not allowed until InfoSec approves.

## Regulatory hooks (detail in Sprint 3, increment 3.9)
DPDP (India) and GDPR: account numbers and names are personal data, so minimise, mask and set retention. EU AI Act: human oversight, logging, explainability. Our approval gate and audit trail are the evidence.
