# Effort and deployment notes per option (Platform and DevOps · Day 5 daily assignment)

Feeds: feasibility and cost scores (options-matrix.md), build cost (cost-model.md, ROI v1).
All effort is **assumed** (A), in person-days (pd), for production-ready pilot scope at full desk scale. Pilot-slice-only build for B ≈ 70 pd.

## Build effort
| Work item | A. KB copilot | B. Workflow | C. Agent |
|---|---|---|---|
| Discovery and design (done in Sprint 1, ongoing) | 5 | 8 | 12 |
| KB: S3 ingest, chunking, vector store, citations | 10 | 10 | 10 |
| Analyst UI (chat / approval console stub) | 8 | 10 | 10 |
| Classification + structured output + retry | — | 6 | 4 |
| Rule checks (SSI fields, allocation sum, price tolerance) | — | 8 | 4 |
| MCP wrappers for trade and SSI lookups | — | 8 | 8 |
| Orchestration (Step Functions / LangGraph fixed graph) | — | 10 | — |
| Agent loop, tool design, step budget, interrupts, memory | — | — | 30 |
| AgentCore Runtime / Gateway / Identity set-up | — | — | 12 |
| Approval gate with task tokens + audit log | — | 10 | 12 |
| Batch file writer + response reader (Settlement Core) | — | 8 | 8 |
| Guardrails, injection defences, masking | 4 | 6 | 12 |
| Golden set, evals (incl. trajectory evals for C) | 6 | 10 | 20 |
| IaC, CI/CD with eval gate, dashboards, alarms | 7 | 8 | 12 |
| Security review, red-team, panel actions | 5 | 4 | 12 |
| Training, rollout, runbook | — | 4 | 4 |
| **Total person-days** | **45** | **110** | **170** |
| Contingency (higher where less proven) | 10% | 20% | 30% |
| **Build at USD 568/pd (A)** | **USD 28k** | **USD 75k** | **USD 126k** |

## Deployment notes
| | A | B | C |
|---|---|---|---|
| Core services | Bedrock KB, vector store, Bedrock models, Guardrails, Lambda/API Gateway for the UI | A's services + Step Functions (Standard), Lambda tools, EventBridge/SQS + DLQ for the end-of-day batch | A's services + AgentCore Runtime, Memory, Gateway, Identity; MCP servers |
| Deploy unit | KB + one Lambda | State machine + Lambdas (one IAM role each) | Container image on AgentCore + MCP servers |
| Can a stranger deploy it? | Yes, one CDK stack | Yes, CDK stack; state machine is self-documenting | Harder: container build, AgentCore config, Gateway targets, OAuth |
| Rollback | Re-point KB / redeploy Lambda | Versioned state machine; alias switch | Runtime version endpoint; prompt + tool versions must move together |
| Run-time cost drivers | Vector store floor | Vector store floor; tokens tiny | Tokens (13× B); vector store; AgentCore |
| Support load (run cost) | 0.25 FTE | 0.5 FTE | 1.0 FTE (trajectory drift, model changes, tool versioning) |
| Region dependence | KB + Nova in-region ✔ | All steps in-region ✔ (Nova Micro + Nova Pro) | Robust agent model only via US cross-region profile ✗ (open question) |
| Legacy fit | n/a (no writes) | Batch file = one more workflow state at 18:00 IST cut-off ✔ | Batch write must be pulled **out** of the agent into a deterministic step anyway |

## Platform recommendation
B is the easiest to operate safely. Every step is visible in the Step Functions console, retries and the DLQ are configuration, and the batch cut-off is a scheduled EventBridge rule. Whichever option is chosen, **the Settlement Core write stays a deterministic, human-approved step.**
