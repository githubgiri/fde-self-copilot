# 03 Options (increments 1.7 and 1.8, Day 5 assignment)

| Inc. | Artefact | File | One-line summary |
|---|---|---|---|
| 1.8 | Solution spectrum + break types on the ladder | [solution-spectrum.md](solution-spectrum.md) | Lowest rung per break type; buy vs build per component |
| 1.7 | Token and cost model (3 options) | [cost-model.md](cost-model.md) + **section below (tokens only)** | Real Bedrock prices; tokens measured on the pack; B ≈ USD 0.004/break |
| 1.8 | Weights (from stakeholders, averaged) | [weights.md](weights.md) | Fit 30 · Cost 15 · Feasibility 15 · Adoption 15 · Security 25 |
| 1.8 | Spike log (20 breaks + 120 emails) | [spike-log.md](spike-log.md) | Small model 19/20; prompt v2 107/120; injections 17/18 |
| 1.8 | Options trade-off matrix + sensitivity | [options-matrix.md](options-matrix.md) | A 3.80 · B 3.70 · C 2.90 after the data pack; tie broken by evidence |
| 1.8 | Recommendation | [recommendation.md](recommendation.md) | **B, deterministic workflow + approval, for the pilot slice** |
| Day 5 | Value case (Client Lead) | [value-case.md](value-case.md) | Slice 18.2 → 10.5 min (42%) |
| Day 5 | Effort and deployment (Platform) | [effort-and-deployment.md](effort-and-deployment.md) | A 45 · B 110 · C 170 person-days |
| Day 5 | Security evidence (Trust and Eval) | [security-evidence.md](security-evidence.md) | What each option touches, writes, and where a person approves |
| Day 5 | Pitch (five beats) | [pitch.md](pitch.md) | Answer first |

---
## Token cost model: tokens only (trainer ask, Day 5)
Scope: **model tokens only**: input, cached input (read/write), output and reasoning. Fixed floors (vector store, Step Functions, AgentCore), people and build cost stay in [cost-model.md](cost-model.md).
Reproduce: `python3 scripts/token_cost_model.py` → `evals/results/token_cost_model.json`. Token sizes were **measured on the synthetic data pack** with each model family's tokenizer (Nova: `converse` usage; Claude: Bedrock `count_tokens`).

### 1. What we measured from the synthetic data (tokens, mean / max)
| Input | Source in the pack | Nova tokenizer | Claude tokenizer | Used for |
|---|---|---|---|---|
| SOP document | 40 SOPs in `data/sops/` | 195 / 680 | 212 / 739 | Retrieved context: top-5 KB chunks → **1,500 tokens** assumed (5 × ~300, conservative vs 195 mean) |
| Counterparty email | 120 `.eml` in `data/emails/` | 70 / 109 | 71 / 111 | Case text (60% of breaks arrive with an email) |
| Ticket description | 300 tickets | 33 / 67 | – | Case text (other 40%) |
| Lookup facts (trade + SSI + confirmation, masked JSON) | 50 sampled tickets joined to trades, SSI, confirmations | 328 / 347 | 291 / 306 | Facts passed to answer / draft / agent |
| Analyst question | 10 sample questions | 10 / 16 | – | Option A |
| Static prefix (system + policy pack: SOP-00, SOP-03, SOP-19 + tool specs for C) | prompts in `scripts/token_cost_model.py` | A 391 · B 867 | C 1550 | Candidate for **prompt caching** |

### 2. Assumptions
| Assumption | Value | Source |
|---|---|---|
| Volume | 1,200 breaks/day × 22 days = **26,400 breaks/month** | S (ops dashboard) |
| Prices, USD per 1M tokens (us-east-1) | Nova Micro 0.035 in / 0.14 out / 0.00875 cache read / 0 cache write · Nova Pro 0.80 / 3.20 / 0.20 / 0 · Sonnet 4.5 (US profile) 3.30 / 16.50 / 0.33 / 4.125 · Titan Embed v2 0.02 | M: AWS Price List API; Titan = list price, verify |
| **Reasoning tokens** | Billed at the **output** price. Only option C uses a reasoning model: Sonnet 4.5 extended thinking, **700 tokens per turn** (budget 1,024, ~70% used); the previous turn's thinking is passed back once as input | A |
| **Prompt caching** | Only a static prefix **≥ 1,024 tokens** can be cached (verify per model); 5-minute TTL; at ~2.2 breaks/min the cache stays warm → **98% read, 2% write** | A |
| Retrieved SOP text | 1,500 tokens per retrieval | A from measured SOP sizes |
| Option A usage | 3 questions on 80% of breaks; **conversation history grows** (Q2 re-sends Q1 + A1, Q3 re-sends both); 400 output tokens per answer | Day 4 assumption; output M (probe: 418) |
| Option B shares | Classify 100%, extract fields 60% (breaks with an email), answer 100%, draft 60%; rule checks use no tokens | A (Day 4: draft on 60%) |
| Option C turns | 4 turns: lookups → SOP search → propose message → confirm; context grows every turn | M (probe: 3 to 4 calls, never hit the 8-call limit) |

### 3. Option A: knowledge-base copilot (Nova Pro)
| Step | Model | Share of breaks | Input | Cache read | Cache write | Output | Reasoning | USD per call |
|---|---|---|---|---|---|---|---|---|
| Q1 answer (history 0 tok) | Nova Pro | 80% | 1,901 | 0 | 0 | 400 | 0 | 0.00280 |
| Q2 answer (history 410 tok) | Nova Pro | 80% | 2,311 | 0 | 0 | 400 | 0 | 0.00313 |
| Q3 answer (history 820 tok) | Nova Pro | 80% | 2,721 | 0 | 0 | 400 | 0 | 0.00346 |
| query embeddings (3) | Titan Embed v2 | 80% | 30 | 0 | 0 | 0 | 0 | 0.00000 |
| **Per break (weighted by share)** | | | **5,570** | **0** | **0** | **960** | **0** | **0.0075** |

### 4. Option B: deterministic workflow (Nova Micro + Nova Pro)
| Step | Model | Share of breaks | Input | Cache read | Cache write | Output | Reasoning | USD per call |
|---|---|---|---|---|---|---|---|---|
| classify (Nova Micro) | Nova Micro | 100% | 307 | 0 | 0 | 4 | 0 | 0.00001 |
| extract fields from email (Nova Micro) | Nova Micro | 60% | 142 | 0 | 0 | 90 | 0 | 0.00002 |
| rule checks: SSI compare, allocation sum, tolerance | code (no LLM) | 100% | 0 | 0 | 0 | 0 | 0 | 0.00000 |
| retrieve SOP: query embedding | Titan Embed v2 | 100% | 60 | 0 | 0 | 0 | 0 | 0.00000 |
| answer: cause + next step, cited (Nova Pro) | Nova Pro | 100% | 2,775 | 0 | 0 | 170 | 0 | 0.00276 |
| draft counterparty message (Nova Pro) | Nova Pro | 60% | 1,385 | 0 | 0 | 200 | 0 | 0.00175 |
| **Per break (weighted by share)** | | | **4,058** | **0** | **0** | **348** | **0** | **0.0038** |

### 5. Option C: agent on AgentCore (Claude Sonnet 4.5, extended thinking)
| Step | Model | Share of breaks | Input | Cache read | Cache write | Output | Reasoning | USD per call |
|---|---|---|---|---|---|---|---|---|
| turn 1: read case, call get_trade + get_ssi | Sonnet 4.5 | 100% | 56 | 1,519 | 31 | 120 | 700 | 0.01434 |
| turn 2: read lookups, call search_sop | Sonnet 4.5 | 100% | 1,070 | 1,519 | 31 | 60 | 700 | 0.01670 |
| turn 3: read SOP passages, call propose_message | Sonnet 4.5 | 100% | 2,630 | 1,519 | 31 | 300 | 700 | 0.02581 |
| turn 4: confirm queued, final summary | Sonnet 4.5 | 100% | 2,950 | 1,519 | 31 | 120 | 700 | 0.02389 |
| **Per break (weighted by share)** | | | **6,706** | **6,076** | **124** | **600** | **2,800** | **0.0807** |

### 6. Summary (tokens only)
| | A · Knowledge base | **B · Workflow** | C · Agent |
|---|---|---|---|
| Input tokens per break (uncached) | 5,570 | **4,058** | 6,706 |
| Cached input tokens per break (read + write) | 0 | **0** | 6,200 |
| Output tokens per break | 960 | **348** | 600 |
| Reasoning tokens per break | 0 | **0** | 2,800 |
| **USD per break** | 0.0075 | **0.0038** | 0.0807 |
| **USD per month** (26,400 breaks) | 198 | **101** | 2,132 |
| USD per year | 2,379 | **1,215** | 25,579 |
| One eval run over the pack (300 tickets + 120 emails) | 3.15 | **1.61** | 33.91 |
| Embedding the 40 SOPs into the KB (one-off) | 0.0002 | 0.0002 | 0.0002 |

### 7. Reasoning, explained
- **Why B is cheapest:** the rule checks cost 0 tokens. The small model does the high-volume, short jobs (classify: 307 in / 4 out). Only two steps use Nova Pro.
- **Why A costs ~2× B despite doing less:** every follow-up question re-sends the conversation, so input grows from 1,901 to 2,721 tokens by the third question. Three answers also produce 3× the output tokens.
- **Why C costs ~21× B: reasoning tokens.** Of C's $0.0807 per break, **reasoning is $0.0462 (57%)**, uncached input $0.0221 (context re-read every turn), output $0.0099, cache $0.0025. Sonnet's output price (16.50) is 5× its input price, and thinking is billed as output.
- **Caching:** only C's static prefix (system + tool specs + policy pack = 1,550 tokens) clears the 1,024-token minimum. It saves **$474/month** ($2,605 → $2,132). A (391) and B (867) prefixes are **too short to cache**. Adding 1 to 2 worked examples would take B past 1,024 tokens: better answers, and the prefix becomes cacheable at 75% off (~$20/month saving; small).

### 8. Sensitivity (USD per month, one change at a time)
| Change | A | B | C |
|---|---|---|---|
| Base | 198 | 101 | 2,132 |
| No prompt caching | 198 | 101 | 2,605 |
| Retrieved SOP text 3,000 tokens (not 1,500) | 274 | 133 | – |
| C reasoning 0 / 1,500 / 3,000 tokens per turn | – | – | 729 / 3,735 / 6,740 |
| Batch inference for eval runs (not live work) | eval runs −50% | eval runs −50% | eval runs −50% |

**Takeaway:** at the pilot volume, tokens are small for A and B (about $100 to $200 a month) and dominated by retrieved SOP text. C's token bill is driven by **reasoning** (one reasoning-budget setting moves it from $729 to $6,740 a month). That is a cost the deterministic workflow avoids by design. This supports the B recommendation; full cost including fixed floors and people is in [cost-model.md](cost-model.md).

**Why this differs from the token lines in [cost-model.md](cost-model.md) (Day 4: A $236 · B $89 · C $1,162 per month):** that model used 3 probe breaks plus a flat +2,000-token retrieval guess. This one uses token sizes **measured on the whole pack**, re-sends A's growing conversation history, adds B's extract step, and gives C 4 turns plus **reasoning tokens** (C without reasoning: $729/month). The ranking is unchanged: **B < A ≪ C**.

**Effect on the full cost model:** `cost-model.md` and the ROI still use the Day 4 token lines. With reasoning, C's cloud run cost rises from about $1,568 to **about $2,540 a month**, and its year-1 total from about $185k to **about $197k**. A and B change by under $30 a month. The recommendation is unchanged.
