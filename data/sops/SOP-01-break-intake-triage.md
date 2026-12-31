# SOP-01 Break intake and triage

> SYNTHETIC: Northbridge Securities ops wiki (training data pack). Not a real procedure.

Owner: Settlement Operations · Version 1.0 · Effective 2026-04-01 · Classification: Internal · Status: Current

## 1.1 Purpose
How a new break is received, classified and assigned. Every break must have a ticket before work starts.

## 1.2 Intake
1. Breaks arrive from the matching platform feed, custodian rejections, counterparty emails and the end-of-day Settlement Core response file.
2. The intake analyst creates a ticket with the trade ID, counterparty ID, market and settlement date.
3. Duplicate breaks on the same trade are linked, not re-opened.

## 1.3 Classify
Assign exactly one break type: SSI mismatch, Missing or wrong allocation, Price or quantity mismatch,
Unmatched confirmation, Insufficient securities, Corporate-action impact. If two apply, choose the one
that blocks settlement first and note the other in the ticket.

## 1.4 Severity
- High: settles today, or value above INR 50 crore, or a client complaint is open.
- Medium: settles next business day.
- Low: everything else.

## 1.5 Assign
High-severity breaks go to a senior analyst. Others are assigned round-robin within the team.
