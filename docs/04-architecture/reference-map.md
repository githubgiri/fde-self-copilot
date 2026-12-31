# AWS reference map for Option B, and a least-privilege policy (Day 6, Lab B)

Owner: Giri Prasath Velumani (Solution Architect + Platform hats) · Draft for Sprint 2 increment 2.9

## 1. One box per service
```mermaid
flowchart LR
  subgraph In["Inbound"]
    E[Counterparty emails / PDFs] --> S3in[(S3: inbound/)]
    T[Break ticket feed] --> SQS[[SQS breaks queue + DLQ]]
  end
  S3in -- S3 event --> EB{{EventBridge rule}}
  EB --> SQS
  SQS --> L0[Lambda: start run]
  L0 --> SF[Step Functions Standard: one execution per break]
  SF --> FL[Bedrock Flows: classify → lookups/rules → retrieve → answer → draft]
  FL --> BR[(Bedrock models: Nova Micro, Nova Pro)]
  FL --> KB[(Bedrock Knowledge Base on S3 Vectors: 40 SOPs)]
  FL --> LT[Lambda: trade + SSI lookups, rule checks]
  FL --> GR[Bedrock Guardrails]
  SF -- callback token --> UI[Ops console via API Gateway]
  UI -- APPROVE / EDIT / REJECT --> SF
  SF --> LB[Lambda: batch writer]
  LB --> S3b[(S3: core/drop/ 18:00 IST)]
  EB2{{EventBridge 17:30 schedule}} --> LB
  S3b --> CORE[Settlement Core legacy]
  CORE --> S3r[(S3: core/response/)]
  S3r -- S3 event --> LR[Lambda: response reader → reopen rejects]
```
| Need | Service | Why (Day 6 rule: simplest service that meets the need) |
|---|---|---|
| Store SOPs, emails, batch and response files | **S3** (private, encrypted with KMS, versioned) | Durable, cheap, and object events start work |
| Absorb bursts of breaks, never lose a failed one | **SQS + dead-letter queue** | A queue smooths bursts; the DLQ keeps failures for inspection |
| Start work on a new file or at 17:30 | **EventBridge** | Event rules and schedules |
| The ordered model steps | **Bedrock Flows** | Trainer's choice for B: visual, versioned, prompt nodes + Lambda + KB nodes |
| Wait for a person, then write | **Step Functions** (callback token) | Flows has no human-pause node; Step Functions waits for the approval and records every run |
| One small job: lookups, rules, batch writing | **Lambda** (one role each) | Stateless, cheap, one job per function |
| One safe address for the analyst console | **API Gateway** | Authentication and throttling, internals hidden |
| Models and retrieval | **Bedrock** (Nova Micro / Pro in-region), **Knowledge Bases**, **Guardrails** | Managed; data stays in the region |

**Where a person must approve:** the `UI → SF` arrow. Nothing reaches `Lambda: batch writer` or an outbound send without it.
**Box nobody could map yet:** the ops console UI itself (a small web app behind API Gateway; build in Sprint 2 or reuse the client's console).

## 2. Least privilege: from wide to narrow
The wide policy from the Day 6 slide (`bedrock:*` on `*`) would let the workflow call any model, delete knowledge bases or change guardrails. The Flows execution role needs exactly this:
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {"Sid": "InvokeTwoModels", "Effect": "Allow", "Action": ["bedrock:InvokeModel"],
     "Resource": ["arn:aws:bedrock:us-east-1::foundation-model/amazon.nova-micro-v1:0",
                  "arn:aws:bedrock:us-east-1::foundation-model/amazon.nova-pro-v1:0"]},
    {"Sid": "RetrieveFromSopKb", "Effect": "Allow", "Action": ["bedrock:Retrieve"],
     "Resource": "arn:aws:bedrock:us-east-1:${AccountId}:knowledge-base/${SopKbId}"},
    {"Sid": "ApplyOneGuardrail", "Effect": "Allow", "Action": ["bedrock:ApplyGuardrail"],
     "Resource": "arn:aws:bedrock:us-east-1:${AccountId}:guardrail/${GuardrailId}"},
    {"Sid": "CallLookupLambdaOnly", "Effect": "Allow", "Action": ["lambda:InvokeFunction"],
     "Resource": "arn:aws:lambda:us-east-1:${AccountId}:function:sdc-lookups"}
  ]
}
```
Also in [infra/iam/flows-execution-role.json](../../infra/iam/flows-execution-role.json). Rules applied: **roles, not keys**; a trust policy that lets only `bedrock.amazonaws.com` assume the role; no wildcard actions; named resources. No S3 write: only the batch-writer Lambda can write to `core/drop/`, under its own role.
