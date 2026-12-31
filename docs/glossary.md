# Glossary: terms used in the Settlement Desk Copilot project

Short explanations, grouped by the course day and deck step where each term first matters. The Sprint 1 deck's glossary slide is generated from this file.

## Domain basics (used throughout)
| Term | Meaning |
|---|---|
| Trade break | Our record and the counterparty's disagree, so it can't settle |
| Settlement | Securities go one way, money the other |
| T+1 / T+2 | Settlement due 1 or 2 business days after the trade |
| Settlement fail | Missed settlement date: penalties, complaints |
| Counterparty | The other firm in the trade |
| Custodian | The bank that holds the securities |
| SSI | Saved delivery details: account, bank code, place |
| Allocation | Splitting one block trade across client funds |
| Corporate action | Dividend, split or merger hitting a pending trade |
| Four-eyes | A second person approves before anything goes out |
| Settlement Core | Legacy system, no API: one batch file at 18:00 |

## Day 1 · Steps 01–03 · way of working, discovery
| Term | Meaning |
|---|---|
| FDE | Consultant + product manager + engineer, owns the outcome |
| FDE lifecycle | Discover → frame → options → build → prove; a loop |
| S / M / A | Every number: Said, Measured or Assumed |
| Stakeholder map | Everyone involved, on a power × interest grid |
| Champion / gatekeeper / sceptic | Pushes for it / can block it / doubts it |
| Rules → agent ladder | Rules, RPA, workflow, LLM step, agent: lowest that works |
| Agent | AI that picks its own next step and calls tools |

## Day 2 · Steps 04–05 · interviews, success criteria
| Term | Meaning |
|---|---|
| Interview arc | Open, walk the last case, quantify, constraints, close |
| Playback | Three-sentence summary read back to confirm |
| Success criterion | Metric, baseline, target, method, owner, date |
| Metric families | Outcome, operations, quality, guardrail |
| Guardrail metric | Must not get worse while the target improves |
| Hard gate | Must always hold, e.g. unapproved writes = 0 |
| Stop rule | Agreed in advance: when to change course |
| Golden set | Hand-labelled cases used to score every version |
| Precision / recall | Alerts that were right / real cases caught |

## Day 3 · Steps 06–08 · problem framing, value
| Term | Meaning |
|---|---|
| Problem statement | One page, sourced numbers, no solution named |
| Scope in / out | What the pilot does, and won't do |
| Assumption vs constraint | A belief to check / a fact to design around |
| As-is / to-be map | Work today / with the change and approval points |
| Value narrative | Today → cost → change → proof → ask |
| Capacity vs cash | Time freed is money only if it is used |
| CAPEX / OPEX | One-off build cost / monthly running cost |
| Payback | Build cost ÷ monthly net benefit |
| Sensitivity line | How the answer moves if one input is wrong |

## Day 4 · Steps 09–10 · options, cost
| Term | Meaning |
|---|---|
| Solution spectrum | SaaS → managed AWS → workflow → agent → custom |
| Build vs buy | Buy commodity parts, build integration and controls |
| RAG / Knowledge Bases | Look up documents first, answer with citations |
| Vector store | Search index behind RAG; a fixed monthly cost |
| Bedrock Flows | Managed fixed-step workflow (Option B) |
| Bedrock Agents | Managed agent that picks tools (Option C) |
| Token | A chunk of text, ~¾ of a word; the billing unit |
| Input / output tokens | Sent to / written by the model (output costs more) |
| Prompt caching | Re-use a long, fixed prompt start at a discount |
| Reasoning tokens | The model's thinking, billed as output |
| Batch inference | ~50% cheaper for work nobody waits on |

## Day 5 · Steps 11–12 · evidence, decision
| Term | Meaning |
|---|---|
| Spike | Small logged test: a signal, not a rate |
| Prompt injection | Hidden instructions in an input, e.g. an email |
| Weights | How much each criterion counts; locked first |
| Weighted total | Σ(score × weight) ÷ 100 |
| Tie rule | Within 0.1 is a tie: decide on evidence |

## Day 6 · Steps 13–14 · AWS, LLM fundamentals
| Term | Meaning |
|---|---|
| IAM role / least privilege | Roles, not keys; only the named actions needed |
| S3 | Durable file storage; new files can start work |
| Lambda | Small on-demand function, one job |
| Step Functions | Auditable steps that can wait for a person |
| SQS + dead-letter queue | Absorbs bursts; keeps failed messages |
| EventBridge | Starts work on an event or a schedule |
| API Gateway | One safe front door: auth, throttling |
| Converse API | One Bedrock request shape for many models |
| stopReason / usage | Why it stopped / tokens in and out: always log |
| Structured output | Validated JSON; retry once, then fail cleanly |
| Tool use | Model asks, your code decides (and can require approval) |
| Context window | Token budget for prompt, retrieved text and answer |
