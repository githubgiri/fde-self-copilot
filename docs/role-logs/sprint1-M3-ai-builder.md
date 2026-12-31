# Role log: Sprint 1 · AI Builder (Giri Prasath Velumani)
*Draft. Personalise before the gate.*

**Owned:** sandbox readiness and first Converse call (1.0), data profiling (`scripts/baseline_check.py`), feasibility spike, token measurements (Day 4), classify spike on 20 breaks and the A/B/C probe (Day 5).

**Decided, and why**
1. **Hand-labelled all 20 breaks before running any model.** Otherwise the labels drift towards the model's answers.
2. **Ran three models, not one.** "Start small, move up only when the eval says so": the small model won (19/20), so we do not move up for classification.
3. **Added 2 adversarial cases to the 10 extra breaks.** The brief says the emails contain pasted instructions; we needed to see it fail early.
4. **Reported "19 of 20, a signal", never "95%".**
5. **Generated the synthetic data pack** (`scripts/generate_data_pack.py`, seeded): 5,000 trades, 150 SSIs, 300 tickets, 120 emails (18 injections), 60 PDFs (12 scanned), 40 SOPs (6 seeded contradictions), 10 policies, plus mock trade/SSI services and a mock Settlement Core.
6. **Profiled it and reported the finding that hurt our own case**: in-scope breaks take ~18 min, not 22, so B's desk-wide projection fell from 13.0 to 15.7 min (ROI v1.1).
7. **Prompt v2 on 120 emails: 79 → 107 correct, injections 9 → 17 of 18.** Forwarded third-party notes still misroute, so routing needs rule checks.

**Merged:** `src/sdc/spikes/*`, `data/breaks`, `data/sops`, `evals/results/*`, `docs/03-options/spike-log.md` (reviewed by Trust and Eval), `docs/01-discovery/baseline-and-readiness.md` (reviewed by Platform).

**Would change:** add one-line type definitions to the prompt before the first run (the B01 confusion), and run each case 3 times to measure stability properly instead of discovering it by accident.

**My five-line pick:** B · a tiny model classifies well enough · the agent costs 14× in tokens for little gain · risk: injection fooled every model · re-test when type definitions and Guardrails are in.

## Handover note → Sprint 2 (self-handover: notes for when I next wear the AI Builder hat)
- **Open:** the data pack (rerun `baseline_check.py`); prompt with type definitions and ignore-instructions; stability (3 runs per case).
- **Decisions:** Nova Micro for classify; Nova Pro for answer/draft; in-region model IDs only.
- **Watch:** 2.1 needs **100% valid JSON with retry**. Use a tool schema (Day 4 notebook section 10). Log tokens and cost per call via `bedrock_util.converse`. Never pass full account numbers to the model.
