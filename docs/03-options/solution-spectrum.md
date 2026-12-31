# Solution spectrum scan (Solution Architect · Sprint 1 · Day 4 Try it 1)

Five rungs, buy to build: **SaaS copilot → Managed AWS (Knowledge Bases, Agents) → Workflow (Step Functions, Flows) → Agent framework on AgentCore → Custom build.**
Rule: move right only when the rung on the left cannot meet the success criteria. Each step right buys control and costs effort, risk and run cost.

## 1. The three options on the spectrum
| Option | Rung | What it is, as we would build it | What to test |
|---|---|---|---|
| **A. Knowledge-base copilot** | 2: Managed AWS | Bedrock Knowledge Base over the SOPs in S3, vector store, Nova Pro answers with citations, Guardrails. Analyst asks questions in a chat. **No actions, no drafts** | Does answer-only move minutes per break enough? |
| **B. Deterministic workflow** | 3: Workflow | Step Functions (Standard) per break: classify (Nova Micro) → **rule checks** (SSI fields, allocation sum, price tolerance) → read-only lookups → KB retrieval → draft (Nova Pro) → **task-token wait for analyst approval** → send via console / batch file line. Built as a LangGraph graph with fixed edges in Sprint 2 to meet the program's build track | Does a fixed path cope with messy breaks and free-text emails? |
| **C. Agent with approval gate** | 4: Agent on AgentCore | LangGraph agent on AgentCore Runtime, tools through MCP / AgentCore Gateway, model picks tools and order (Sonnet 4.5 for robustness), step budget, interrupt before any send or write | Is the extra flexibility worth the cost, testing and security burden? |

Rung 1 (SaaS copilot) was considered and **rejected**: no custom approval flow, no batch integration with Settlement Core, and data-handling control is whatever the vendor allows (Day 4 build-versus-buy). Rung 5 (custom build) is used only for the **integration and controls** (batch file writer, MCP wrappers). "Buy the commodity parts, build only the integration and controls."

## 2. Build versus buy, per component
| Component | Buy / build | Why |
|---|---|---|
| SOP retrieval | **Buy** (Bedrock Knowledge Bases) | Commodity; citations built in |
| Models | **Buy** (Bedrock) | Approved platform; no hosting |
| PII / injection filters | **Buy** (Bedrock Guardrails) + our own rules | Managed filters; add domain rules (account-number masking) |
| Orchestration | **Buy** (Step Functions) / framework (LangGraph) | Auditable state machine |
| Trade / SSI lookups | **Build** thin MCP wrappers on the mock REST apps | No product fits; read-only |
| Settlement Core integration | **Build** batch file writer + response reader | Legacy, batch only: "the strongest reason to build" (Day 4 quiz 2) |
| Approval UI | **Build** minimal (ops console stub) | Four-eyes and audit trail are client-specific |

## 3. Break types on the ladder (feeds the matrix)
See `docs/01-discovery/pain-point-log.md` section 2. Summary: 4 of 6 types (80% of volume) have a fixed path, so **workflow**. Corporate actions (9%) are the only real agent candidate. Allocation was placed **lower** than we first thought (**rule**, not workflow).

## 4. When not to use an agent (Day 4): how each applies here
| Test | Applies? | Evidence |
|---|---|---|
| The path is known | **Yes**, for 80% of breaks | SOP-04 / SOP-05 steps are fixed |
| The input is structured | **Mostly**: SSI fields, allocation sums, prices | Systems inventory |
| Errors are costly | **Yes**: a wrong SSI becomes a fail; possible fraud | SOP-04 4.3; risk register R2 |
| Latency matters | Partly: analyst waits for a proposal | C measured up to 14 s per break vs B 3.5 to 8 s |
| It must be auditable | **Yes**: compliance requires a full audit trail | Interview 3 |
| The saving is small | **Yes on the pilot slice**: C 10.8 vs B 10.5 min. Desk-wide C gains ~2.5 min, almost all on corporate actions (phase-2 candidate) | ROI v1.1 |
Five of six signs point away from an agent for the pilot slice.
