# Token and cost model (increment 1.7)

> **Update (Day 5):** the measured, tokens-only model on the trainer's chosen services (A Bedrock Knowledge Bases, B Bedrock Flows, C Bedrock Agents) is in [README.md, section "Token cost model"](README.md). It supersedes the token lines below: A $182 · B $88 · C $1,816 per month. Fixed floors and people costs below still apply.

Owner: Solution Architect · Tokens measured by: AI Builder · Floors and support: Platform and DevOps
Reproduce: `python3 scripts/sprint1_models.py` → `evals/results/sprint1_numbers.json`

Acceptance: tokens per break estimated by step ✔ · two AWS options costed in the Pricing Calculator ✔ (three costed here; calculator links below)

## ASSUMPTIONS (inputs first, each with a source)
| Input | Value | Source |
|---|---|---|
| Volume | 1,200 breaks/day × 22 days = **26,400 breaks/month** | S, ops dashboard |
| Nova Micro | USD 0.035 in / 0.14 out per 1M tokens | **M**, AWS Price List API, us-east-1, 2026-12-31 |
| Nova Pro | USD 0.80 in / 3.20 out | M, Price List API |
| Claude Sonnet 4.5 (US cross-region profile) | USD 3.30 in / 16.50 out | M, Price List API (regional rate) |
| Deck teaching prices | 0.50/2.00 small, 3.00/15.00 large | Replaced: real small-model price is **14× lower** |
| Tokens per call | from the options probe on 3 breaks | M, spike-log.md part 2 |
| Retrieved SOP text | +2,000 input tokens per call that carries SOP text | A: stand-in SOPs are ~700 tokens; a real KB returns ~5 chunks. Replace after 2.3 |
| Vector store floor | OpenSearch Serverless, 2 OCU × USD 0.24 × 730 h = **USD 350/month** | A: published list price, **verify in calculator**; S3 Vectors is the cheaper alternative |
| Logs, metrics, alarms | USD 40/month | A |
| Step Functions (B) | 12 transitions/break × USD 0.025 per 1,000 | A: list price, verify |
| AgentCore Runtime (C) | 20 s active CPU/break, 1 vCPU + 2 GB, USD 0.0895/vCPU-h + 0.00945/GB-h | A: list price, verify; billed on active CPU only |
| Support and model-change effort | A 0.25 / B 0.5 / C 1.0 FTE at USD 3,409/month (INR 3 lakh) | A: Platform effort notes |
| FX | INR 88 = USD 1 | A: used only to convert the client's INR figures; all results in USD |

## STEPS: tokens per break, by step (as we would build each option)
| Option | Step | Model | Tokens in | Tokens out | Calls per break | USD per break |
|---|---|---|---|---|---|---|
| A | Answer an SOP question (cited) | Nova Pro | 975 + 2,000 | 418 | 2.4 (3 questions × 80% of breaks) | 0.0089 |
| B | Classify | Nova Micro | 100 | 4 | 1.0 | 0.000004 |
| B | Answer from SOP | Nova Pro | 683 + 2,000 | 172 | 1.0 | 0.0027 |
| B | Draft counterparty message | Nova Pro | 683 | 172 | 0.6 (60% of breaks) | 0.0007 |
| B | **Total** | | | | | **0.0034** |
| C | Agent loop (3 calls: tools → SOP → propose) | Sonnet 4.5 | 5,259 + 4,000 | 815 | 1 loop | **0.0440** |

## OPTION A: KB copilot (calculator lines, monthly)
| Line | Monthly quantity | USD / month |
|---|---|---|
| Nova Pro input tokens | 26,400 × 2.4 × 2,975 = 188.5M | 151 |
| Nova Pro output tokens | 26,400 × 2.4 × 418 = 26.5M | 85 |
| Vector store (OpenSearch Serverless, 2 OCU) | 1,460 OCU-h | 350 |
| Logs and monitoring | | 40 |
| **Total** | | **≈ 626** |
Calculator link: `<paste the saved estimate link>`

## OPTION B: deterministic workflow (calculator lines, monthly)
| Line | Monthly quantity | USD / month |
|---|---|---|
| Nova Micro classify | 2.6M in, 0.1M out | < 1 |
| Nova Pro answer + draft | 81.6M in, 7.2M out | 88 |
| Vector store (OpenSearch Serverless, 2 OCU) | 1,460 OCU-h | 350 |
| Step Functions Standard | 316,800 transitions | 8 |
| Logs and monitoring | | 40 |
| **Total** | | **≈ 487** |
Calculator link: `<paste the saved estimate link>`

## OPTION C: agent on AgentCore (monthly)
| Line | USD / month |
|---|---|
| Sonnet 4.5 tokens | 1,162 |
| Vector store | 350 |
| AgentCore Runtime | 16 |
| Logs and monitoring | 40 |
| **Total** | **≈ 1,568** |

## COMPARE
| | A | **B** | C |
|---|---|---|---|
| Cloud run cost / month | USD 626 | **USD 487** | USD 1,568 |
| Cloud run cost / year | USD 7,500 | **USD 5,800** | USD 18,800 |
| Variable (token) cost per break | USD 0.0089 | **USD 0.0034** | USD 0.044 |
| Full run cost per break incl. floors + support | USD 0.056 | **USD 0.083** | USD 0.189 |
| Build, one-off (effort notes) | USD 28k | **USD 75k** | USD 126k |
| **Year-1 total cost of ownership** | **USD 46k** | **USD 101k** | **USD 185k** |
| Drafts messages? | No | Yes, with approval | Yes, with approval |

**What the numbers say:** tokens are a rounding error next to analyst time (USD 3.00 per break). The fixed **vector store floor** is the biggest cloud line for A and B. **People** (build and support) are the biggest cost overall. As in the Day 4 demo, B costs less than A to run *and* does more: A asks the large model three questions per break, while B asks once and uses a tiny model to classify.

## SENSITIVITY (option B, one change at a time, USD/month)
| Change | New total | Effect |
|---|---|---|
| Base case | 487 | |
| Answer and draft on Sonnet 4.5 instead of Nova Pro | 821 | +334 |
| Retrieved SOP text ×3 (+6,000 tokens per answer) | 571 | +84 |
| Vector store on **S3 Vectors** (~USD 5) instead of OpenSearch Serverless | **142** | **−345** |
| Twice the volume (shorter settlement cycle) | 584 | +97 |
| Prompt caching on the static SOP-00 prefix | not modelled | Nova cache reads ~75% cheaper; small in absolute terms |
| Batch inference for nightly re-scoring / evals | not modelled | 50% off; applies to evals, not live handling |

**Biggest lever: the vector store choice**, not the model. Then model choice for answer and draft.

## OPEN: not yet measured
- Real KB retrieval size (replace the +2,000 assumption after 2.3)
- Actual OpenSearch Serverless minimum in the approved region, and whether S3 Vectors is allowed
- **Approved region**: if it is not us-east-1, prices and model availability change
- Support effort: the Platform estimate, not yet validated with the client's run team
- Calculator links: create one estimate per option at calculator.aws with the lines above, save, paste the links
