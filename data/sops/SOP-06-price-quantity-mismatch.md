# SOP-06 Price or quantity mismatch

> SYNTHETIC: Northbridge Securities ops wiki (training data pack). Not a real procedure.

Owner: Settlement Operations · Version 1.0 · Effective 2026-04-01 · Classification: Internal · Status: Current

## 6.1 Purpose
The confirmation price, quantity or amount differs from our booking.

## 6.2 Check
1. Compare booked price, quantity, gross amount, commission and net amount with the confirmation.
2. Price differences within tolerance (**0.10% of price** for equities) are accepted and settled at our price.
3. Quantity differences are never within tolerance.

## 6.3 Resolve
- If our booking is wrong, ask the front office to amend it (front office approves).
- If the counterparty is wrong, send a query with both values (SOP-03).
- If fees differ, see SOP-06B.

## 6.4 Escalate
Escalate if the counterparty disputes after one exchange, or if the difference exceeds INR 1 lakh.
