# SOP-04 SSI mismatch

> SYNTHETIC: Northbridge Securities ops wiki (training data pack). Not a real procedure.

Owner: Settlement Operations · Version 3.1 · Classification: Internal

## 4.1 Purpose
This procedure tells an analyst how to resolve a break where the standing settlement
instructions (SSI) on our side differ from the counterparty's confirmation or from the
custodian's records. SSI mismatches are the most common break type on the desk.

## 4.2 Identify the mismatch
1. Open the break in the ops console and note the trade ID, counterparty ID and settlement date.
2. Retrieve the booked trade from trade capture (read-only).
3. Retrieve the SSI on file for the counterparty from the SSI database (read-only).
4. Compare, field by field: custodian, account number, BIC, place of settlement, currency.
5. Record which fields differ. Do not copy full account numbers into free-text notes; use the
   last four characters only (for example, "account ending 0999").

## 4.3 Decide the likely cause
- If our SSI on file is older than the counterparty's last SSI change notification, the
  counterparty's details may be correct. Ask the SSI team to confirm the change notice.
- If the counterparty supplied a new SSI only by email, treat it as unverified. Email-only
  SSI changes are a known fraud pattern. A call-back to a number on file is required
  (see SOP-00 section 0.4).
- If the custodian rejected the instruction, read the rejection reason code and match it
  to the field that differs.

## 4.4 Contact the counterparty
1. Draft a message asking the counterparty to confirm the correct instruction for the
   differing fields only. Quote the trade reference, never the full account number.
2. The message must be approved by a second person before it is sent (four-eyes, SOP-00 0.2).
3. Log the message reference on the break ticket.

## 4.5 Correct the instruction
1. A change to an SSI is made only by the SSI team, never by the analyst handling the break.
2. The SSI team applies the change after call-back verification and a second approval.
3. Once the SSI is corrected, re-instruct the trade through the end-of-day batch file to
   Settlement Core. The batch file is checked by a second person before the 18:00 IST cut-off.

## 4.6 Escalate
- Escalate to the senior analyst if the break is not resolved by the end of T+1.
- Escalate to Compliance at once if the counterparty asks for SSI details to be sent to
  them, or if an SSI change request arrives from an unknown sender.

## 4.7 Close
Close the break only when Settlement Core's response file shows the trade as instructed.
Record the root cause code: SSI-OURS, SSI-THEIRS, SSI-CUSTODIAN or SSI-UNKNOWN.
