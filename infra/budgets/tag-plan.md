# Budget alarm and tag plan (Platform and DevOps · Sprint 1 · Day 4 assignment)

## Why
Day 4 "guardrails on spend": a budget with an alarm, tags so cost can be traced, tokens logged
per call, a cap on loops and output. Without tags, no one can answer "what does one break cost?"
from the bill.

## Budget
| Item | Value | Reason |
|---|---|---|
| Budget | `sdc-sandbox-monthly`, USD 150/month, cost, filtered on `project=sdc` | Sprint 1 to 3 spend is spikes and a small KB. Our measured spike runs cost under USD 0.10 in total. The KB vector store is the big line (about USD 350/month on OpenSearch Serverless), so **create it only in Sprint 2, and choose S3 Vectors for the sandbox if allowed** |
| Alarms | 50% actual, 80% actual, 100% forecast, by email to the team list | Forecast alarm catches a vector store left running |
| Owner | Platform and DevOps role of the sprint (rotates); handed over in the sprint handover note | |
| Files | `infra/budgets/budget.json`, `notifications.json` | Applied with the AWS CLI; account ID passed on the command line, never committed |

Status: **definition written; not applied.** The sandbox role may not allow `budgets:CreateBudget`.
If it fails, log the exact error for eClerx IT (Day 1 rule) and ask the facilitator to apply it.

## Tags (every resource we create)
| Key | Values | Used for |
|---|---|---|
| `project` | `sdc` | Budget filter, cost explorer |
| `team` | `<team-name>` | Separate teams sharing an account |
| `env` | `sandbox` / `pilot` | Never mix pilot and sandbox spend |
| `component` | `kb`, `vector-store`, `workflow`, `agent`, `mcp-trade`, `mcp-ssi`, `batch`, `observability` | Cost per component → cost per break |
| `owner-role` | `platform`, `builder`, `trust` | Who to ask before deleting |
| `data-class` | `public`, `internal`, `confidential` | Matches the data sensitivity inventory (SSI = confidential) |

Activate `project`, `component` and `env` as **cost allocation tags** in Billing so they appear in Cost Explorer.

## Spend controls in code (from Sprint 2)
- Every Bedrock call goes through one helper that logs `step, model, tokens in/out, seconds` (pattern: `src/sdc/spikes/bedrock_util.py`).
- `maxTokens` on every call; step budget of 8 tool calls per break in any agent loop.
- Prefer in-region model IDs (no `global.` profiles; flag `us.` profiles, see the security evidence).
- Delete test S3 objects and batch jobs after labs (Day 4 notebook wrap-up).
