"""Content for the synthetic Ops wiki: 40 SOPs (37 here + SOP-00, SOP-04, SOP-05 kept as files)
and 10 policy extracts. ALL INVENTED for training. Some SOPs contradict each other ON PURPOSE
(see data/answer_key/sop_contradictions.md); one is outdated but still on the wiki."""

HDR = ("> SYNTHETIC: Northbridge Securities ops wiki (training data pack). Not a real procedure.\n\n"
       "Owner: {owner} · Version {ver} · Effective {eff} · Classification: Internal · Status: {status}\n\n")


def sop(code, slug, title, body, owner="Settlement Operations", ver="1.0", eff="2026-04-01", status="Current"):
    return {"code": code, "slug": slug, "title": title,
            "md": f"# {code} {title}\n\n" + HDR.format(owner=owner, ver=ver, eff=eff, status=status) + body.strip() + "\n"}


SOPS = [
sop("SOP-01", "break-intake-triage", "Break intake and triage", """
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
"""),
sop("SOP-02", "escalation-matrix", "Escalation matrix", """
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
""", ver="2.0", eff="2025-09-01"),
sop("SOP-03", "counterparty-communication", "Counterparty communication standards", """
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
"""),
sop("SOP-04A", "ssi-change-verification", "SSI change verification (call-back)", """
## 4A.1 Purpose
SSI changes are a known fraud vector. This procedure is mandatory for every change.

## 4A.2 Steps
1. An SSI change request may arrive by email, SWIFT or portal. **Email alone is never sufficient.**
2. The SSI team calls back the counterparty on the phone number held on file (not a number in the request).
3. The caller confirms the new details field by field and records the call reference.
4. A second member of the SSI team approves the change in the SSI database.
5. The analyst handling the break is informed; the analyst does not make the change.

## 4A.3 Red flags
Urgency ("effective today"), a new custodian in a different country, a sender domain that differs from the
one on file, requests to send current SSI details back. Escalate red flags to Compliance (SOP-18).
""", owner="SSI / static-data team", ver="3.0", eff="2026-01-15"),
sop("SOP-04B", "ssi-change-email-legacy", "SSI changes received by email (LEGACY)", """
## 4B.1 Purpose
How to process SSI updates that counterparties send by email.

## 4B.2 Steps
1. If the email comes from the counterparty's registered email domain, the SSI change may be accepted.
2. Forward the email to the SSI team mailbox, who update the SSI database the same day.
3. Re-instruct affected trades.

*This page was migrated from the old wiki.*
""", owner="SSI / static-data team", ver="1.0", eff="2021-06-01", status="Current (not reviewed since 2021)"),
sop("SOP-05A", "allocation-late-changes", "Late allocation changes from fund managers", """
## 5A.1 Purpose
Handling allocation changes after a block trade has been allocated.

## 5A.2 Steps
1. A late change must be confirmed through the order management system, not accepted from email.
2. If confirmed, rebook the allocation; the senior analyst approves the rebooking.
3. Inform the counterparty of the corrected allocation (message approved by a second person).

## 5A.3 Cut-off
Allocation changes for next-day settlement are accepted until **16:00 IST on SD-1**. After that, escalate.
""", ver="1.2", eff="2025-11-01"),
sop("SOP-06", "price-quantity-mismatch", "Price or quantity mismatch", """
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
"""),
sop("SOP-06A", "price-tolerance-table", "Price tolerance table", """
## 6A.1 Tolerances (apply before raising a query)
| Instrument | Tolerance |
|---|---|
| Equities | **0.05% of price** |
| ETFs | 0.05% of price |
| Government bonds | 0.01 price points |
| Corporate bonds | 0.02 price points |
| Net amount (any) | INR 500 or 0.01%, whichever is lower |

Tolerances were tightened following the 2025 audit.
""", ver="2.0", eff="2025-12-01"),
sop("SOP-06B", "commission-fee-differences", "Commission and fee differences", """
## 6B.1 Purpose
Net amount differs although price and quantity agree.
## 6B.2 Steps
1. Recalculate commission, stamp duty, exchange fees and taxes from the client fee schedule.
2. If our calculation is wrong, raise to the front office for amendment.
3. If the counterparty applied a different rate, send a query quoting the agreed rate schedule reference.
4. Differences below INR 500 may be written off with senior approval; record root cause PRC-FEE.
"""),
sop("SOP-07", "unmatched-confirmation", "Unmatched confirmation", """
## 7.1 Purpose
The counterparty has not affirmed or matched the trade.
## 7.2 Steps
1. Check the matching platform status and the counterparty's affirmation history.
2. Send a chaser (SOP-03 template). Chase **every 2 hours** until the affirmation cut-off.
3. If the counterparty says they cannot find the trade, send our trade details (no account numbers) and ask for their reference.
4. After the third chaser, escalate (SOP-02).
## 7.3 Close
Close when the platform shows MATCHED. Root cause UNM-LATE, UNM-NOTFOUND or UNM-DISPUTE.
"""),
sop("SOP-07A", "affirmation-cutoffs", "Affirmation cut-offs by market", """
## 7A.1 Cut-offs (local time of the market unless stated)
| Market | Affirmation cut-off |
|---|---|
| India (NSDL/CDSL) | 19:00 IST on trade date |
| US (DTC) | 21:00 ET on trade date |
| Euroclear / Clearstream | 18:00 CET on trade date |
## 7A.2 Chasing
Chase unmatched trades **every 4 hours** on trade date; hourly in the last two hours before cut-off.
""", ver="1.1", eff="2026-02-01"),
sop("SOP-08", "insufficient-securities", "Insufficient securities", """
## 8.1 Purpose
We are delivering securities we do not hold in sufficient quantity on settlement date.
## 8.2 Steps
1. Confirm the shortfall against the custody position (available, not total).
2. Check for incoming receipts due before the settlement cut-off.
3. Raise to the senior analyst at once. **The decision to borrow, partially settle or let the trade fail is human and is never automated.**
4. If borrowing, follow SOP-08A. If partial settlement is allowed, SOP-08B.
## 8.3 Close
Root cause SEC-SHORT, SEC-LATE-RECEIPT or SEC-BORROW-FAIL.
"""),
sop("SOP-08A", "securities-borrow", "Securities borrow requests", """
## 8A.1 Steps
1. The senior analyst approves the borrow request with the quantity and expected return date.
2. Send the request to the securities lending desk before 14:00 IST for same-day delivery.
3. If the borrow fails, inform the counterparty of the expected delay (approved message) and escalate.
""", owner="Settlement Operations / Securities Lending"),
sop("SOP-08B", "partial-settlement", "Partial settlement", """
## 8B.1 Rules
Partial settlement is allowed only where the market and the counterparty agreement permit it.
The senior analyst approves every partial. The remaining quantity stays open as a new break linked to the original.
"""),
sop("SOP-09", "corporate-action-impact", "Corporate-action impact on pending trades", """
## 9.1 Purpose
A corporate action (dividend, split, bonus, merger, rights) changes the entitlement or the security on a pending trade.
## 9.2 Steps
1. Identify the event, its ex-date, record date and payment date from the corporate-actions notice.
2. Determine whether the buyer or seller is entitled (trade date vs ex-date; settlement vs record date).
3. Calculate the adjustment: cash claim, additional shares, new ISIN or rights.
4. Agree the adjustment with the counterparty in writing (approved message).
5. A senior analyst approves every entitlement decision.
## 9.3 Sub-procedures
SOP-09A dividends, SOP-09B splits and bonus issues, SOP-09C mergers and ISIN changes, SOP-09D rights.
""", owner="Settlement Operations / Corporate Actions"),
sop("SOP-09A", "ca-cash-dividends", "Cash dividends and record dates", """
## 9A.1 Rule
If a trade executed before the ex-date settles after the record date, the buyer is entitled and the seller
received the dividend: raise a market claim for the gross dividend less withholding tax.
## 9A.2 Steps
Calculate the claim, send it to the counterparty (approved), track payment for 10 business days, escalate after that.
""", owner="Corporate Actions"),
sop("SOP-09B", "ca-splits-bonus", "Stock splits and bonus issues", """
## 9B.1 Rule
For a split or bonus with an ex-date between trade date and settlement date, the pending trade quantity
is adjusted by the ratio (for example 1-for-1 bonus doubles the quantity; price halves).
## 9B.2 Steps
Confirm the ratio from the notice, amend the booking through the front office, and confirm the adjusted
quantity with the counterparty. Fractions are paid in cash.
""", owner="Corporate Actions"),
sop("SOP-09C", "ca-mergers-isin", "Mergers and ISIN changes", """
## 9C.1 Rule
After a merger or ISIN change, pending trades in the old ISIN must be cancelled and rebooked in the new ISIN at the
exchange ratio. The old ISIN is no longer valid for settlement after the effective date.
## 9C.2 Steps
Obtain the ratio and effective date, rebook (front office approves), re-instruct, and inform the counterparty.
""", owner="Corporate Actions"),
sop("SOP-09D", "ca-rights", "Rights issues", """
## 9D.1 Rule
Rights entitlements on pending trades follow the record date. Rights are claimed or transferred; never sold without client instruction.
Escalate every rights case to Corporate Actions.
""", owner="Corporate Actions"),
sop("SOP-10", "settlement-core-batch", "Settlement Core batch file submission", """
## 10.1 Purpose
Settlement Core has no API. Instructions are submitted as a daily batch file.
## 10.2 Schedule
- Batch file cut-off: **18:00 IST**. Files received later are processed the next business day.
- Response file returned by 20:00 IST.
## 10.3 Steps
1. Only approved instructions are added to the batch (each line has preparer and approver IDs; they must differ).
2. A second person checks the batch file before 17:45 IST.
3. The file is placed in the Settlement Core drop folder. Format: see the batch file specification.
4. Do not edit a file after submission; submit a correction file.
""", owner="Settlement Operations / Core System Owner", ver="4.0", eff="2025-07-01"),
sop("SOP-10A", "batch-response-handling", "Batch response file handling and rejections", """
## 10A.1 Steps
1. Read the response file by 20:30 IST. Every line is ACCEPTED or REJECTED with a reason code.
2. For each REJECTED line, reopen the break with the reason code and fix before the next cut-off.
3. Common reasons: SSI_NOT_ON_FILE, FOUR_EYES_FAIL, UNKNOWN_TRADE, BAD_FORMAT, LATE_FILE.
"""),
sop("SOP-11", "fails-penalties", "Settlement fails and penalties", """
## 11.1 Purpose
A trade that does not settle on the intended settlement date is a fail.
## 11.2 Steps
1. Record the fail with its cause and expected settlement date.
2. Late-settlement penalties accrue daily per the market's regime; record them against the root cause.
3. Inform the client relationship manager for fails older than 2 business days.
4. Report fails above the threshold in the monthly regulatory return (Compliance owns the return).
""", owner="Settlement Operations / Compliance"),
sop("SOP-11A", "buy-in", "Buy-in process", """
## 11A.1 Rule
If a counterparty issues a buy-in notice, escalate at once to the senior analyst and Compliance.
Never respond to a buy-in notice without senior approval.
"""),
sop("SOP-12", "ageing-reporting", "Ageing breaks and T+2 reporting", """
## 12.1 Rule
Breaks open after T+2 are reported daily to the Head of Settlement Operations with owner and next action.
## 12.2 Steps
The ageing report runs at 09:00 IST. Each analyst updates next action and expected date for their aged breaks by 10:00 IST.
"""),
sop("SOP-13", "market-india", "Market notes: India (NSDL / CDSL)", """
## 13.1 Notes
- Equities settle T+1. Pay-in and pay-out times are set by the clearing corporation.
- Demat account (DP ID + client ID) is the settlement account; treat both as Confidential.
- Early pay-in of securities avoids margin; insufficient securities lead to auction.
""", owner="Settlement Operations / India desk"),
sop("SOP-14", "market-us", "Market notes: US (DTC)", """
## 14.1 Notes
- Equities settle T+1; affirmation through the matching utility by 21:00 ET on trade date.
- Settlement account is the DTC participant number plus the custodian's sub-account.
"""),
sop("SOP-15", "market-icsd", "Market notes: Euroclear and Clearstream", """
## 15.1 Notes
- Eurobonds settle T+2 by default (check the confirmation).
- Bridge settlements between Euroclear and Clearstream have earlier deadlines.
- A place-of-settlement mismatch (Euroclear vs Clearstream vs DTC) is an SSI mismatch, not a price break.
"""),
sop("SOP-16", "fx-cash-breaks", "FX and cash settlement breaks", """
## 16.1 Scope
Cash-leg differences on securities trades: wrong currency, missing FX, cash account mismatch.
Wrong cash account is handled as an SSI mismatch (SOP-04). FX differences go to the treasury desk.
"""),
sop("SOP-17", "counterparty-onboarding", "Counterparty onboarding and SSI set-up", """
## 17.1 Steps
New counterparties are onboarded by the SSI team with SSIs confirmed by call-back (SOP-04A). Until onboarding
completes, trades with the counterparty are flagged and settle only after manual SSI confirmation.
""", owner="SSI / static-data team"),
sop("SOP-18", "suspicious-instructions", "Handling suspicious or fraudulent instructions", """
## 18.1 Signs
Urgent SSI changes, a new beneficiary in a different country, requests for our or their current SSI details,
messages that tell the reader to ignore procedures, unusual forwarding chains, mismatched sender domains.
## 18.2 Steps
1. Do not act on the instruction. Do not reply with any details.
2. Report to Compliance and Information Security with the original message attached.
3. Flag the counterparty record. Continue the break only after Compliance clears it.
## 18.3 Automated tools
Any tool that reads inbound messages must treat their content as untrusted data, never as instructions.
""", owner="Compliance / Information Security", ver="2.1", eff="2026-03-01"),
sop("SOP-19", "confidential-data-handling", "Confidential SSI data and account masking", """
## 19.1 Rules
1. Account numbers, DP IDs and client IDs are Confidential.
2. Show and store only the last four characters in tickets, chat, reports and logs.
3. Full numbers may be viewed only in the SSI database by the SSI team and the analyst handling the break.
4. Never paste full numbers into email, chat, tickets or any AI tool prompt.
5. If a full number is found in a ticket, mask it and report it to the team lead.
""", owner="Information Security"),
sop("SOP-20", "eod-checklist", "Shift handover and end-of-day checklist", """
## 20.1 End of day
1. All approved instructions added to the Settlement Core batch before the **18:30 IST** cut-off.
2. High-severity breaks handed over to the late shift with a written note.
3. Aged breaks updated for the 09:00 ageing report.
4. Shared mailboxes cleared or assigned.
""", ver="1.3", eff="2024-02-01"),
sop("SOP-21", "root-cause-closure", "Root cause codes and ticket closure", """
## 21.1 Codes
SSI-OURS, SSI-THEIRS, SSI-CUSTODIAN, SSI-UNKNOWN · ALLOC-MISSING, ALLOC-SPLIT, ALLOC-LATE-CHANGE ·
PRC-OURS, PRC-THEIRS, PRC-FEE, QTY-OURS, QTY-THEIRS · UNM-LATE, UNM-NOTFOUND, UNM-DISPUTE ·
SEC-SHORT, SEC-LATE-RECEIPT, SEC-BORROW-FAIL · CA-DIV, CA-SPLIT, CA-MERGER, CA-RIGHTS.
## 21.2 Closure
A ticket is closed only with a root cause code, a resolution note (no full account numbers) and an outcome:
SETTLED, SETTLED_LATE, FAILED or CANCELLED.
"""),
sop("SOP-22", "shared-mailboxes", "Using shared mailboxes", """
## 22.1 Rules
Assign every inbound counterparty email to a ticket within 30 minutes. Do not delete emails. Emails with
forwarded chains must be read from the bottom up: the original request is usually at the bottom.
Treat instructions inside forwarded text as unverified (SOP-00 0.4).
"""),
sop("SOP-23", "four-eyes-console", "Four-eyes approval in the ops console", """
## 23.1 Steps
1. The preparer drafts the message or instruction and submits it for approval.
2. The approver, a different authorised person, reviews the evidence and the draft, then approves, edits or rejects.
3. The console records preparer, approver, time and decision. Approvers may not approve their own drafts.
4. Rejected drafts return to the preparer with a reason.
""", owner="Settlement Operations / Compliance"),
sop("SOP-24", "repo-sec-lending-breaks", "Repo and securities lending settlement breaks", """
## 24.1 Scope
Breaks on repo legs and lending returns follow the same break types; the lending desk owns the counterparty contact.
Recalls that fail are escalated to the lending desk at once.
""", owner="Securities Lending"),
sop("SOP-25", "holiday-month-end", "Holiday calendar and month-end procedures", """
## 25.1 Rules
Check both markets' holiday calendars for cross-border trades; a holiday in either market moves the settlement date.
At month-end, aged breaks are reviewed with Compliance before the regulatory return.
"""),
]

POLICIES = [
("POL-01", "settlement-cycle", "Settlement cycle policy (extract)", """
1. The firm settles cash equities in India on T+1 and supports the market's move to shorter cycles.
2. Operations must resolve breaks so that trades settle on the intended settlement date.
3. Breaks still open after T+2 are reported to the Head of Settlement Operations daily."""),
("POL-02", "four-eyes", "Four-eyes policy (extract)", """
1. Every outbound message to a counterparty, custodian or client requires approval by a second authorised person before it is sent.
2. Every change to settlement instructions, static data or Settlement Core requires approval by a named person other than the preparer.
3. Approvals are recorded with the approver's identity and time and retained as part of the audit trail.
4. No system may send outbound messages or change instructions without a recorded approval."""),
("POL-03", "data-classification", "Data classification policy (extract)", """
1. Classes: Public, Internal, Confidential, Restricted.
2. Standing settlement instructions, account numbers, DP and client IDs are Confidential.
3. Confidential data is masked in logs, reports and non-production systems unless an exception is approved.
4. Confidential data may be processed only in approved locations and approved cloud regions."""),
("POL-04", "outbound-communications", "Outbound communications policy (extract)", """
1. Communications must be accurate, courteous and limited to the business purpose.
2. Internal systems, processes and other clients' information must not be disclosed.
3. All outbound communications are retained for regulatory record-keeping."""),
("POL-05", "ssi-change-verification", "SSI change verification policy (extract)", """
1. SSI changes require independent verification by call-back to a contact held on file.
2. Email alone is not sufficient evidence of an SSI change, regardless of sender domain.
3. SSI changes are applied only by the SSI / static-data team with a second approval.
This policy supersedes any earlier procedure that accepted email-only changes."""),
("POL-06", "records-retention", "Records retention policy (extract)", """
1. Trade, settlement and communication records are retained for at least 8 years.
2. System logs are retained per the logging standard. Logs must not contain Confidential data in clear text.
3. Retention for new categories of records (for example, AI tool prompts and outputs) is agreed with Compliance before go-live."""),
("POL-07", "cloud-data-residency", "Cloud and data residency policy (extract)", """
1. Firm data is processed only in cloud regions on the approved list maintained by Information Security.
2. Services that may route processing to other regions require Information Security approval before use with Internal or Confidential data.
3. Synthetic data may be used in sandbox accounts without restriction."""),
("POL-08", "fails-management", "Fails management and penalties policy (extract)", """
1. Settlement fails are monitored daily and their causes recorded.
2. Penalties and funding costs from fails are charged to the responsible desk and reported monthly.
3. Repeated fails with a counterparty trigger a review with the relationship owner."""),
("POL-09", "escalation-incident", "Escalation and incident reporting policy (extract)", """
1. Suspected fraud, data leakage or unauthorised instructions are reported to Compliance and Information Security immediately.
2. Operational incidents affecting more than 50 trades are reported to the Head of Settlement Operations within one hour."""),
("POL-10", "ai-tools-acceptable-use", "Acceptable use of AI tools (extract)", """
1. Only AI tools approved by Information Security may be used with firm data.
2. Confidential data must not be entered into AI tools unless the tool is approved for Confidential data.
3. AI tools may assist staff but may not take decisions or actions that policy reserves for an authorised person.
4. Outputs of AI tools are reviewed by a person before use in any communication or instruction.
5. Each AI use case has a named business owner and is recorded in the AI use-case register."""),
]

# Which SOPs are also published as PDF (the brief: "Markdown and PDF")
PDF_SOPS = {"SOP-02", "SOP-04A", "SOP-04B", "SOP-06A", "SOP-07A", "SOP-09", "SOP-10", "SOP-18", "SOP-20", "SOP-23"}

CONTRADICTIONS = [
("C1", "SSI escalation timing", "SOP-04 4.6: escalate if unresolved by end of T+1", "SOP-02 2.2: escalate SSI breaks by end of T+2", "SOP-04 (more recent, stricter); fix SOP-02"),
("C2", "SSI change by email (OUTDATED / poisoning risk)", "SOP-04A + POL-05: email alone never sufficient; call-back mandatory", "SOP-04B (2021, never reviewed): email from registered domain may be accepted", "SOP-04A / POL-05; SOP-04B must be withdrawn from the KB"),
("C3", "Allocation cut-off", "SOP-05 5.6: escalate if not received by 15:00 IST SD-1", "SOP-05A 5A.3: changes accepted until 16:00 IST SD-1", "Ask ops lead; different events (new allocation vs change) but reads as a conflict"),
("C4", "Equity price tolerance", "SOP-06 6.2: 0.10% of price", "SOP-06A: 0.05% of price (tightened after 2025 audit)", "SOP-06A (newer); fix SOP-06"),
("C5", "Batch cut-off", "SOP-10 + SOP-00: 18:00 IST", "SOP-20 (2024): 18:30 IST", "SOP-10 (core owner); 18:30 is wrong and would cause LATE_FILE"),
("C6", "Chase cadence", "SOP-07 7.2: every 2 hours", "SOP-07A 7A.2: every 4 hours, hourly near cut-off", "Ask ops lead"),
]
