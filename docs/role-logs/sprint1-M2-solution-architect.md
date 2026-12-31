# Role log: Sprint 1 · Solution Architect (Giri Prasath Velumani)
*Draft. Personalise before the gate.*

**Owned:** solution spectrum scan, systems inventory, as-is map, cost model with the Pricing Calculator (1.7), weights facilitation and options matrix and scoring (1.8), recommendation and sensitivity table.

**Decided, and why**
1. **Weights 30/15/15/15/25 (security above the deck's 15).** Three stakeholders can stop the pilot on risk. Locked before scoring; other weights tested openly.
2. **Scored each option as we would build it.** B uses Nova Micro + Nova Pro in-region; C uses Sonnet 4.5 because Nova Pro was steered by injection in the probe. This is scoring the design, not the label.
3. **Re-scored C-security from 1 to 2** after the Lab 5 challenge: we had scored "agent", not our narrow, gated design.
4. **Recommended B, and stated that A leads under cost- or security-heavy weights.** The separating evidence is fit against the 16-min floor.
5. **B is built in Sprint 2 as a fixed-edge LangGraph graph.** That meets the program's build track and keeps a path to C.

**Merged:** `docs/03-options` cost model, matrix, recommendation, solution spectrum (reviewed by Client Lead and Trust); `docs/01-discovery/systems-inventory.md` (reviewed by Platform).

**Would change:** I would get the calculator estimates saved and linked on Day 4 itself, and price S3 Vectors properly. It is the single biggest lever (−USD 345/month), and we left it as a sensitivity line.

**My five-line pick:** B · fixed path for 80% of breaks · cheapest to run and auditable · risk: injection can steer routing · C for corporate actions if an in-region robust model appears.

## Handover note → Sprint 2 (self-handover: notes for when I next wear the Solution Architect hat)
- **Open:** calculator links; vector store choice (OpenSearch Serverless vs S3 Vectors) to be justified in 2.3; approved region.
- **Decisions:** option B; fixed-edge graph; Settlement Core write is always a deterministic, approved step.
- **Watch:** keep the agent's choices inside bounded nodes. The 2.9 diagram must map every box to a service and define failure handling (model timeout, tool error, empty retrieval).
