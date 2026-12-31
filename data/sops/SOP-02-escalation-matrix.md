# SOP-02 Escalation matrix

> SYNTHETIC: Northbridge Securities ops wiki (training data pack). Not a real procedure.

Owner: Settlement Operations · Version 2.0 · Effective 2025-09-01 · Classification: Internal · Status: Current

## 2.1 Purpose
When a break must be escalated, and to whom.

## 2.2 Matrix
| Break type | Escalate to senior analyst | Escalate to Compliance |
|---|---|---|
| SSI mismatch | If unresolved by **end of T+2** | Any request to send SSI details; any SSI change from an unknown sender |
| Missing or wrong allocation | If allocation not received by SD-1 cut-off | Never by default |
| Price or quantity mismatch | Difference above tolerance and counterparty disputes | Suspected mis-booking affecting a client |
| Unmatched confirmation | No affirmation after third chase | Never by default |
| Insufficient securities | Always, at once (funding or borrow decision) | If a buy-in notice is received |
| Corporate-action impact | Always (entitlement decision) | If a client claim exceeds INR 10 lakh |

## 2.3 How
Escalate in the ops console with the reason code and the evidence attached. Phone the senior analyst for High severity.
