# 03 Options (increments 1.7 and 1.8, Day 5 assignment)

| Inc. | Artefact | File | One-line summary |
|---|---|---|---|
| 1.8 | Solution spectrum + break types on the ladder | [solution-spectrum.md](solution-spectrum.md) | Lowest rung per break type; buy vs build per component |
| 1.7 | Token and cost model (3 options) | [cost-model.md](cost-model.md) + **section below (tokens only: KB / Flows / Agents)** | Real Bedrock prices; tokens measured on the pack; B ≈ USD 0.003/break |
| 1.8 | Weights (from stakeholders, averaged) | [weights.md](weights.md) | Fit 30 · Cost 15 · Feasibility 15 · Adoption 15 · Security 25 |
| 1.8 | Spike log (20 breaks + 120 emails) | [spike-log.md](spike-log.md) | Small model 19/20; prompt v2 107/120; injections 17/18 |
| 1.8 | Options trade-off matrix + sensitivity | [options-matrix.md](options-matrix.md) | A 3.80 · B 3.70 · C 2.90 after the data pack; tie broken by evidence |
| 1.8 | Recommendation | [recommendation.md](recommendation.md) | **B, deterministic workflow + approval, for the pilot slice** |
| Day 5 | Value case (Client Lead) | [value-case.md](value-case.md) | Slice 18.2 → 10.5 min (42%) |
| Day 5 | Effort and deployment (Platform) | [effort-and-deployment.md](effort-and-deployment.md) | A 45 · B 110 · C 170 person-days |
| Day 5 | Security evidence (Trust and Eval) | [security-evidence.md](security-evidence.md) | What each option touches, writes, and where a person approves |
| Day 5 | Pitch (five beats) | [pitch.md](pitch.md) | Answer first |

---
## Token cost model: tokens only, on the trainer's chosen services
**A = Amazon Bedrock Knowledge Bases · B = Amazon Bedrock Flows · C = Amazon Bedrock Agents.**
Scope: model tokens only: input, cached input (read/write), output and reasoning. Non-token charges (vector store, Flows node transitions, Lambda) and people stay out; see [cost-model.md](cost-model.md).
Reproduce: `python3 scripts/token_cost_model.py` → `evals/results/token_cost_model.json`.

### 1. Sizes measured on the synthetic data pack (tokens; Nova tokenizer via `converse`, Claude via Bedrock `count_tokens`)
| Input | From the pack | Mean / max (Nova) | Mean / max (Claude) | Used as |
|---|---|---|---|---|
| SOP document | 40 SOPs (`data/sops/`) | 195 / 680 | 212 / 739 | KB chunks: 40 SOPs → **45 chunks** at ≤ 300 tokens, average **173** → top-5 retrieval = **867 tokens** (Claude 902) |
| Counterparty email | 120 `.eml` | 70 / 109 | 71 / 111 | Case text on 60% of breaks |
| Ticket description | 300 tickets | 33 / 67 | – | Case text on 40% of breaks |
| Lookup facts (trade + SSI + confirmation, masked JSON) | 50 tickets joined to trades / SSI / confirmations | 328 / 347 | 291 / 306 | Flow facts; agent observations |
| Analyst question | 10 sample questions | 10 / 16 | – | Option A |
| Our static prompt text | system prompts + policy pack (SOP-00/03/19), tool schemas | B prefix 867 | agent schemas 250 + instruction 70 | Cache candidates |

### 2. Assumptions
| Assumption | Value | Source |
|---|---|---|
| Volume | 1,200 breaks/day × 22 days = **26,400 breaks/month** | S |
| Prices, USD per 1M tokens (us-east-1) | Nova Micro 0.035 in / 0.14 out / 0.00875 cache read · Nova Pro 0.80 / 3.20 / 0.20 · Claude Sonnet 4.5 (US profile) 3.30 / 16.50 / 0.33 cache read / 4.125 cache write · Titan Embed v2 0.02 | M: AWS Price List API; Titan = list price |
| **Hidden service prompts** | KB generation template **350** · KB query-reformulation template **400** · Agents orchestration template **1,800** + KB description 40 | A: verify with model-invocation logging / Agents trace in Sprint 2 |
| **Reasoning tokens** | Bedrock Agents makes the model write a **rationale before every action** (≈ 60 to 150 tokens per step), billed as **output**. A and B use non-reasoning Nova models (0). Extended thinking is **off** (sensitivity below) | A |
| **Cache** | Only a static prefix ≥ 1,024 tokens is cacheable; 98% hit when warm. KB RetrieveAndGenerate: not cached. Flows prompt nodes: B's prefix (867) is below 1,024, so **not cacheable**. Agents: **off in the base case** (support for your model and region to be confirmed); on in the sensitivity | A |
| A (Knowledge Base) | 3 questions on 80% of breaks, in one session. Turns 2 and 3 add a **query-reformulation call** over the history; the generation prompt gets the 5 chunks + question, not the history; 400 output tokens per answer | Day 4; M (probe 418) |
| B (Flows) | Classify 100% · extract 60% (emails) · KB node retrieve-only (embedding) · answer 100% · draft 60% · Condition and Lambda nodes use no tokens. Approval happens in the ops console after the flow returns (Flows has no human-pause node) | A |
| C (Agents) | 5 orchestration steps: get_trade → get_ssi → KB search → propose_message (**user confirmation** = the approval gate) → final answer. Each step re-sends template + schemas + the **growing scratchpad** | A; M (probe used 3 to 4 tool calls) |

### 3. Option A: Bedrock Knowledge Base (RetrieveAndGenerate, Nova Pro)
| Step | Model | Share | Input | Cache read | Cache write | Output | Reasoning | USD / call |
|---|---|---|---|---|---|---|---|---|
| Q1 query embedding | Titan Embed v2 | 80% | 30 | 0 | 0 | 0 | 0 | 0.00000 |
| Q1 generate cited answer from 5 chunks | Nova Pro | 80% | 1,227 | 0 | 0 | 400 | 0 | 0.00226 |
| Q2 query reformulation (history 410 tok) | Nova Pro | 80% | 820 | 0 | 0 | 30 | 0 | 0.00075 |
| Q2 query embedding | Titan Embed v2 | 80% | 30 | 0 | 0 | 0 | 0 | 0.00000 |
| Q2 generate cited answer from 5 chunks | Nova Pro | 80% | 1,227 | 0 | 0 | 400 | 0 | 0.00226 |
| Q3 query reformulation (history 820 tok) | Nova Pro | 80% | 1,230 | 0 | 0 | 30 | 0 | 0.00108 |
| Q3 query embedding | Titan Embed v2 | 80% | 30 | 0 | 0 | 0 | 0 | 0.00000 |
| Q3 generate cited answer from 5 chunks | Nova Pro | 80% | 1,227 | 0 | 0 | 400 | 0 | 0.00226 |
| **Per break (weighted)** | | | **4,657** | **0** | **0** | **1,008** | **0** | **0.0069** |

### 4. Option B: Bedrock Flows (Nova Micro + Nova Pro prompt nodes)
| Step | Model | Share | Input | Cache read | Cache write | Output | Reasoning | USD / call |
|---|---|---|---|---|---|---|---|---|
| Prompt node: classify break (Nova Micro) | Nova Micro | 100% | 307 | 0 | 0 | 4 | 0 | 0.00001 |
| Condition node: route by type | no model | 100% | 0 | 0 | 0 | 0 | 0 | 0.00000 |
| Lambda node: lookups + rule checks (SSI, allocation, tolerance) | no model | 100% | 0 | 0 | 0 | 0 | 0 | 0.00000 |
| Prompt node: extract fields from email (Nova Micro) | Nova Micro | 60% | 142 | 0 | 0 | 90 | 0 | 0.00002 |
| Knowledge base node: retrieve 5 chunks (embedding only) | Titan Embed v2 | 100% | 60 | 0 | 0 | 0 | 0 | 0.00000 |
| Prompt node: answer, cited (Nova Pro) | Nova Pro | 100% | 2,142 | 0 | 0 | 170 | 0 | 0.00226 |
| Prompt node: draft message (Nova Pro) | Nova Pro | 60% | 1,385 | 0 | 0 | 200 | 0 | 0.00175 |
| **Per break (weighted)** | | | **3,425** | **0** | **0** | **348** | **0** | **0.0033** |
Non-token line, for information: ~8.2 node transitions per break ≈ **$7.58/month** (list price, verify).

### 5. Option C: Bedrock Agents (Claude Sonnet 4.5, action groups + KB)
| Step | Model | Share | Input | Cache read | Cache write | Output | Reasoning | USD / call |
|---|---|---|---|---|---|---|---|---|
| step 1: think, call get_trade | Claude Sonnet 4.5 | 100% | 2,216 | 0 | 0 | 50 | 120 | 0.01012 |
| step 2: think, call get_ssi | Claude Sonnet 4.5 | 100% | 2,517 | 0 | 0 | 50 | 100 | 0.01078 |
| step 3: think, search knowledge base | Claude Sonnet 4.5 | 100% | 2,754 | 0 | 0 | 40 | 100 | 0.01140 |
| KB retrieval inside the agent: query embedding | Titan Embed v2 | 100% | 30 | 0 | 0 | 0 | 0 | 0.00000 |
| step 4: think, call propose_message (needs user confirmation) | Claude Sonnet 4.5 | 100% | 3,796 | 0 | 0 | 250 | 150 | 0.01913 |
| step 5: after analyst confirms, final answer | Claude Sonnet 4.5 | 100% | 4,216 | 0 | 0 | 150 | 60 | 0.01738 |
| **Per break (weighted)** | | | **15,529** | **0** | **0** | **540** | **530** | **0.0688** |

### 6. Summary (tokens only)
| | A · Knowledge Base | **B · Flows** | C · Bedrock Agents |
|---|---|---|---|
| Input tokens per break | 4,657 | **3,425** | 15,529 |
| Cached input tokens per break | 0 | **0** | 0 (caching off) |
| Output tokens per break | 1,008 | **348** | 540 |
| Reasoning tokens per break | 0 | **0** | 530 |
| **USD per break** | 0.0069 | **0.0033** | 0.0688 |
| **USD per month** (26,400 breaks) | 182 | **88** | 1,816 |
| USD per year | 2,184 | **1,055** | 21,795 |
| One test run over the pack (300 tickets + 120 emails) | 2.90 | **1.40** | 28.90 |
| Embed the 40 SOPs into the KB (one-off) | 0.0002 | 0.0002 | 0.0002 |

### 7. Reasoning, explained
- **B (Flows) is cheapest:** each prompt node sees only what it needs. The small model does the short, high-volume jobs, and rules and branching run as Condition and Lambda nodes at zero tokens.
- **A (Knowledge Base) is about 2× B:** three answers per break, and every follow-up adds a hidden **query-reformulation** call that grows with the history (820 → 1,230 tokens).
- **C (Bedrock Agents) is about 21× B, mostly from re-sent input, not reasoning.** Each of the 5 steps re-sends the ~2,160-token template, schemas and the growing scratchpad. Of C's $0.0688 per break: **input $0.0512 (74%)**, rationale (reasoning) $0.0087 (13%), actions and answer $0.0089 (13%).
- **Caching is the lever for C:** caching the static agent template, if your model and region support it for Agents, cuts C to **$991/month**. A cannot cache, and B's prefix is too short to be worth caching.
- **Reasoning is the risk for C:** turning on extended thinking (+1,024 tokens per step) takes C to **$4,047/month**.

### 8. Sensitivity (USD per month, one change at a time)
| Change | A | B | C |
|---|---|---|---|
| Base | 182 | 88 | 1,816 |
| Retrieved text 1,500 tokens (longer real SOPs) | 214 | 101 | 1,920 |
| Retrieved text 3,000 tokens | 290 | 133 | 2,182 |
| C: prompt caching on the agent template | – | – | 991 |
| C: extended thinking on (+1,024 tokens/step) | – | – | 4,047 |
| C: Bedrock Agent on Nova Pro instead of Sonnet 4.5 | – | – | 418 (cheaper, but weaker on injection in our spike) |
| Test runs via batch inference | −50% on test runs | −50% | −50% |

**Takeaway:** tokens are small for A and B (under $200 a month at full desk volume). C on Bedrock Agents costs about 20× B, because every step re-sends the agent's template and scratchpad. The recommendation (B) is unchanged.

**Compared with the earlier models:** Day 4 in `cost-model.md` had A $236 · B $89 · C $1,162 per month. The AgentCore version of this section had A $198 · B $101 · C $2,132. The figures now reflect the services the trainer chose, and retrieval is measured on the pack (867 tokens, not 1,500). In the full cost model, C's cloud running cost rises by about **$654/month** against the Day 4 token line. The ranking stays the same: **B < A ≪ C**.

**Implication beyond tokens:** on the solution spectrum, Bedrock Agents is a *managed* rung (2), not the custom AgentCore build (rung 4) we costed in [effort-and-deployment.md](effort-and-deployment.md). That means less build effort but less control over each step. Re-estimate C's effort and B's Step Functions → Flows swap in Sprint 2.
