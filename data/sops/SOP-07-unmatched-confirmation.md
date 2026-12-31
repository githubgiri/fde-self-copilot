# SOP-07 Unmatched confirmation

> SYNTHETIC: Northbridge Securities ops wiki (training data pack). Not a real procedure.

Owner: Settlement Operations · Version 1.0 · Effective 2026-04-01 · Classification: Internal · Status: Current

## 7.1 Purpose
The counterparty has not affirmed or matched the trade.
## 7.2 Steps
1. Check the matching platform status and the counterparty's affirmation history.
2. Send a chaser (SOP-03 template). Chase **every 2 hours** until the affirmation cut-off.
3. If the counterparty says they cannot find the trade, send our trade details (no account numbers) and ask for their reference.
4. After the third chaser, escalate (SOP-02).
## 7.3 Close
Close when the platform shows MATCHED. Root cause UNM-LATE, UNM-NOTFOUND or UNM-DISPUTE.
