# Role log: Sprint 1 · Platform and DevOps (Giri Prasath Velumani)
*Draft. Personalise before the gate.*

**Owned:** repo and CI skeleton (1.0): layout, `.gitignore`, `scripts/check_secrets.sh`, `.github/workflows/ci.yml`, tests. Budgets and cost alarms + tag plan (Day 4). Effort and deployment notes per option (Day 5). Fixed floors and support lines in the cost model.

**Decided, and why**
1. **Secret scan runs locally and in CI** (pattern scan + gitleaks), and CI blocks notebooks with outputs, because outputs can hold the account ID (Day 4 notebook warning).
2. **USD 150/month sandbox budget, with 50%/80%/forecast-100% alarms.** The forecast alarm catches a vector store left running.
3. **Support effort is in the run cost** (0.25/0.5/1.0 FTE). It is the line most teams forget, and it is larger than tokens.
4. **Effort estimates: A 45, B 110, C 170 pd, with 10/20/30% contingency.** Uncertain work gets more contingency, and we say the percentage.

**Merged:** repo skeleton + CI (reviewed by Builder); `infra/budgets/*` (reviewed by Architect); `docs/03-options/effort-and-deployment.md` (reviewed by Client Lead).

**Would change:** apply the budget in the account on Day 4 rather than leaving a definition file. I would also have checked whether the sandbox role allows `budgets:CreateBudget` on Day 1.

**My five-line pick:** B · easiest to deploy and operate safely · a stranger can read the state machine · risk: support effort is a guess · A if the client's run team is very small.

## Handover note → Sprint 2 (self-handover: notes for when I next wear the Platform and DevOps hat)
- **Open:** apply the budget (or log the error for eClerx IT); activate cost allocation tags; check that CI runs on the first PR.
- **Decisions:** tag keys `project, team, env, component, owner-role, data-class`.
- **Watch:** the KB vector store is the first real cost. Create it with tags, choose S3 Vectors in the sandbox if allowed, and delete test resources after labs. Your Sprint 2 deliverables: packaging and deploy scripts, KB infra.
