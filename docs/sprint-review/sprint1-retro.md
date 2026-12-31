# Sprint 1 close: exit gate, retro and handover (Day 6, Lab D)

Owner: Giri Prasath Velumani (solo project, all roles) · Date: 31 Dec 2026

## Exit gate (what the mentor checks)
| Gate item | Status | Evidence |
|---|---|---|
| Stakeholders and problem accepted by the client role-player | **Pending confirmation** at the review | [stakeholder map](../01-discovery/stakeholder-map.md), [problem statement](../01-discovery/problem-statement.md) |
| Success criteria measurable, with baseline and target | Done | [success criteria](../01-discovery/success-criteria.md) |
| Options matrix with cost and value rationale and a preferred option | Done: Option B | [matrix](../03-options/options-matrix.md), [recommendation](../03-options/recommendation.md), [token model](../03-options/README.md) |
| Role logs | Done: one per role (solo) | [role-logs/](../role-logs) |
| Individual assessment (Lab A) | Done | [individual-recommendation.md](individual-recommendation.md) |

## Ten-minute retro
| Keep | Stop | Start |
|---|---|---|
| Measuring instead of assuming: the data pack corrected our 22-minute baseline to 18.2 for the slice | Carrying assumed numbers (5/8/5/4 time split, 9-minute review) for days without a check | Time a real review on 10 breaks in the Sprint 2 demo |
| One script computes every number, so the docs never drift | Late changes to service choices (AgentCore → Bedrock Agents) after the cost model was built | Confirm the target services before costing |
| Redacted AI session logs committed daily | Relying on short-lived Git credential caches mid-session | Push at the end of each lab block |

**One action, with owner:** before Day 8, run the triage call (2.1) on the 120 pack emails and record valid-JSON rate and per-type recall. Owner: Giri Prasath Velumani.

## Handover to Sprint 2 (same owner, next increments)
Sprint 2 = Days 7 to 11: 2.1 structured triage call · 2.2 tool calling · 2.3 SOP knowledge base · 2.4 KB vs LangChain RAG · 2.5 retrieval baseline · 2.6 LangGraph agent · 2.7 MCP servers · 2.8 human approval · 2.9 architecture and AWS map.
Ready for Day 7: [triage schema and prompt](../04-architecture/triage-call-design.md), [reference map and IAM policy](../04-architecture/reference-map.md), mock trade and SSI services (`src/sdc/mock_services/`), 40 SOPs to ingest (`data/sops/`).
Open: approved region; compliance's written answer on four-eyes; upload the data pack to S3 (KMS).
