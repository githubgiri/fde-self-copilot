# Systems inventory (increment 1.3)

Owner: Solution Architect · Reviewed by: Trust and Eval, Platform

Acceptance: systems, owners, access method (API or batch) and data sensitivity ✔. Every system has an owner or an explicit unknown ✔

| System | What it holds | Owner | Access for SDC | Volume / shape | Sensitivity | Red flags / open |
|---|---|---|---|---|---|---|
| Trade capture | Booked trades | Front-office technology (**owner name unknown → ask architect**) | Read-only mock REST, exposed as an **MCP tool** (`get_trade`) | ~40,000 trades/day; 5,000 in the data pack | Internal (client identifiers) | Who approves a production feed? |
| SSI database | Standing instructions per counterparty | **SSI / static-data team** | Read-only mock REST, exposed as an **MCP tool** (`get_ssi`) | 150 counterparties in the pack | **Confidential** (account numbers) | Full account numbers must never reach logs or prompts unmasked |
| Confirmation platform | Counterparty confirmations, PDFs, emails | Ops / confirmation platform owner (**unknown**) | Files in **S3**; Textract or Bedrock for extraction | 60 confirmation PDFs + 120 emails in the pack | Confidential (SSI inside) | Scanned vs digital PDFs? Emails contain **forwarded and injected text** |
| Ops wiki | 40+ SOPs and runbooks | Settlement Operations (Ops lead) | Documents in **S3**, indexed in a **Bedrock Knowledge Base** | 40 docs; some contradict on purpose | Internal | Contradictions and outdated SOPs → poisoning risk |
| Settlement Core (legacy) | Final settlement instructions | **Core settlement system owner** | **No API.** Flat batch file in by **18:00 IST**, response file out by **20:00 IST** (mock S3 drop + response folders) | Daily batch | Confidential | "We are not opening an API." Batch is the standard pattern |
| Ticketing / ops console | Break tickets, timestamps, tags | Ops lead | Export (CSV/JSON) for the baseline; console for analyst UI later | 300 historical tickets in the pack | Internal | Timestamps show elapsed time, not effort |
| Shared mailboxes | Counterparty correspondence | Ops lead | Not connected in the pilot (emails arrive via S3 in the pack) | 120 messages | Confidential | Out of pilot scope; tribal knowledge lives here |
| Bedrock (models, KB, Guardrails) | — | eClerx IT / cloud platform team | Sandbox role (no keys) | — | — | **Approved region?** Sandbox is us-east-1; the brief says "approved region" only |

## Access summary
- **API (read-only):** trade capture, SSI database. Mocks are running code: `src/sdc/mock_services/trade_service.py` (:8081) and `ssi_service.py` (:8082). The SSI service **masks account numbers by default** and offers a `/compare` rule check, so the model never needs the full number. They are wrapped as MCP servers in Sprint 2.
- **Files:** confirmations, emails, SOPs in S3.
- **Batch only:** Settlement Core. This is a hard constraint, and it is why any write is a human-approved batch line, not an agent action. The mock `src/sdc/integrations/mock_settlement_core.py` enforces the 18:00 IST cut-off, four-eyes (preparer ≠ approver) and SSI-on-file checks, and writes a response file.

## Open questions → owner → by when
| Question | Who | By |
|---|---|---|
| Which AWS region is approved, and are cross-region inference profiles (`us.`, `global.`) allowed? | InfoSec + architect | Before Sprint 2 KB build |
| Batch file format and validation rules | Core system owner | Sprint 3 (3.4) |
| Owners of trade capture and confirmation platform | Enterprise architect | Day 6 |
