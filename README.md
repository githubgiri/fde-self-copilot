# Settlement Desk Copilot (SDC)

FDE Capability Program · Technology Track · Evolving project
Client (fictional): **Northbridge Securities**, settlement operations desk
All data in this repo is synthetic. No real client data, no secrets, no model keys.

## Pilot slice
> **SSI mismatches and missing/wrong allocations (about 48% of breaks), for one analyst team:
> read-only trade and SSI lookups, SOP answers with citations, and drafted counterparty messages
> that an analyst approves. No writes to Settlement Core in the pilot.**

Problem statement: [docs/01-discovery/problem-statement.md](docs/01-discovery/problem-statement.md).
Last confirmed with the client role-player: **_<date of the Day 3 Lab 2 confirmation>_**. Status: draft until the role-player confirms it.

## Owner and roles: Sprint 1 (Days 1 to 6)
**Solo project: Giri Prasath Velumani** (GitHub `githubgiri`). Repo: https://github.com/githubgiri/fde-self-copilot

The program defines five roles that rotate every sprint. Working solo, I play **every role in every sprint** and keep one role log per role, so each hat's decisions stay separate and reviewable. Cross-role review is done by switching hats (for example, reviewing the Architect's matrix as Trust and Eval), and recorded in the role logs.

| Role | Owner | Sprint 1 deliverables | Role log |
|---|---|---|---|
| Client Lead | Giri Prasath Velumani | Stakeholder map, discovery interviews, problem statement, ROI v1, value case | [log](docs/role-logs/sprint1-M1-client-lead.md) |
| Solution Architect | Giri Prasath Velumani | Solution spectrum, options matrix and scoring, cost model | [log](docs/role-logs/sprint1-M2-solution-architect.md) |
| AI Builder | Giri Prasath Velumani | Data profiling, synthetic data pack, feasibility spike, sandbox readiness | [log](docs/role-logs/sprint1-M3-ai-builder.md) |
| Platform and DevOps | Giri Prasath Velumani | Repo and CI skeleton, budgets and cost alarms, effort notes | [log](docs/role-logs/sprint1-M4-platform-devops.md) |
| Trust and Eval | Giri Prasath Velumani | Success criteria into eval metrics, data sensitivity inventory, risk register | [log](docs/role-logs/sprint1-M5-trust-eval.md) |

## Sprint 1 increments
| ID | Increment | Where | Status |
|---|---|---|---|
| 1.0 | Repo and sandbox ready | this README, `scripts/check_secrets.sh`, `.github/workflows/ci.yml`, [sandbox readiness](docs/01-discovery/baseline-and-readiness.md) | Done |
| 1.1 | Stakeholder map v1 | [docs/01-discovery/stakeholder-map.md](docs/01-discovery/stakeholder-map.md) | Done |
| 1.2 | Pain-point log and agent screen | [docs/01-discovery/pain-point-log.md](docs/01-discovery/pain-point-log.md) | Done |
| 1.3 | Interviews and system inventory | [interview-notes.md](docs/01-discovery/interview-notes.md), [systems-inventory.md](docs/01-discovery/systems-inventory.md) | Done; notes to be replaced with the team's live notes |
| 1.4 | Success criteria sheet | [docs/01-discovery/success-criteria.md](docs/01-discovery/success-criteria.md), [eval spec](docs/06-eval/eval-metrics.md) | Done |
| 1.5 | Problem statement | [docs/01-discovery/problem-statement.md](docs/01-discovery/problem-statement.md) | Awaiting role-player confirmation |
| 1.6 | Process maps, value narrative, ROI v1 | [docs/02-value/](docs/02-value/) | Done |
| 1.7 | Token and cost model | [docs/03-options/cost-model.md](docs/03-options/cost-model.md) | Done; calculator links to add |
| 1.8 | Options trade-off matrix | [matrix](docs/03-options/options-matrix.md), [recommendation](docs/03-options/recommendation.md), [spike log](docs/03-options/spike-log.md) | Done |
| 1.9 | Sprint review (Day 6) | [docs/sprint-review/day6-readout.md](docs/sprint-review/day6-readout.md) | Script ready |

## Repo layout
```
docs/      01-discovery 02-value 03-options 04-architecture 05-security 06-eval 07-runbook
           role-logs/ sprint-review/
data/      synthetic data pack (Appendix B): 5,000 trades, 150 SSIs, 300 tickets, 120 emails, 60 PDFs, 40 SOPs, 10 policies; see data/README.md
src/sdc/   spikes/ (Sprint 1); mock_services/ (trade + SSI REST mocks); integrations/mock_settlement_core.py; agent/ rag/ mcp_servers/ guardrails/ observability/ (Sprint 2+)
infra/     budgets/ (Sprint 1); CDK or Terraform (Sprint 4)
evals/     results/ of the Sprint 1 spikes; golden_set.jsonl and run_evals.py (Sprint 2 and 4)
scripts/   generate_data_pack.py (+ datapack/), sprint1_models.py (all Sprint 1 numbers), baseline_check.py, check_secrets.sh
tests/     unit tests run in CI
```

## Reproduce the Sprint 1 evidence
```bash
pip install -r requirements.txt
python scripts/generate_data_pack.py                 # synthetic data pack (seeded; already committed)
python scripts/baseline_check.py data/tickets/tickets.csv
PYTHONPATH=src python -m sdc.spikes.classify_spike   # 20 breaks x 3 models, Bedrock, < USD 0.05
PYTHONPATH=src python -m sdc.spikes.options_probe    # options A/B/C on 3 breaks, < USD 0.30
PYTHONPATH=src python -m sdc.spikes.email_spike      # 120 pack emails, prompt v1 vs v2, < USD 0.01
python scripts/sprint1_models.py                     # cost model, ROI v1 + v1.1, matrix, sensitivity
bash scripts/check_secrets.sh && PYTHONPATH=src pytest -q tests
```
Uses the SageMaker execution role in the sandbox region (`us-east-1` here; see the open question on the approved region).

## Working rules
- Small PRs, one per increment, reviewed by someone in a **different role**.
- Disclose AI-assisted commits in the PR description. The author must be able to explain every line.
- No real client data; no secrets; clear notebook outputs before committing.
- From Sprint 4, every PR that changes prompts or retrieval runs the offline eval gate.
