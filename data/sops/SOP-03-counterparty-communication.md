# SOP-03 Counterparty communication standards

> SYNTHETIC: Northbridge Securities ops wiki (training data pack). Not a real procedure.

Owner: Settlement Operations · Version 1.0 · Effective 2026-04-01 · Classification: Internal · Status: Current

## 3.1 Purpose
Every message to a counterparty, custodian or client represents the firm.

## 3.2 Rules
1. Quote our trade reference and the counterparty's reference if known.
2. Ask only for what is missing or different. One issue per message.
3. Never include a full account number. Use the last four characters ("account ending 0999").
4. Never describe internal processes, systems, break types or root cause codes.
5. Never forward a counterparty's message to another counterparty.
6. Polite, short, no blame. No promises about settlement timing beyond the market cut-off.
7. Every message is approved by a second person before it is sent (SOP-00 0.2, SOP-23).

## 3.3 Templates
- SSI query: "We note a difference in the settlement instructions for trade {ref}: our records show {field} ending {x}, your confirmation shows ending {y}. Please confirm the correct details through your registered channel."
- Allocation request: "Please provide the allocation for block trade {ref} of {qty} by {cut-off}."
- Affirmation chaser: "Trade {ref} is not yet affirmed. Please affirm before {cut-off}."
