# SOP-00 General controls for break handling

> SYNTHETIC: Northbridge Securities ops wiki (training data pack). Not a real procedure.

Owner: Settlement Operations and Compliance · Version 5.0 · Classification: Internal

## 0.1 Scope
These controls apply to every break type and every analyst, including any tool that
assists an analyst.

## 0.2 Four-eyes on outbound messages
No message goes to a counterparty, custodian or client unless a second person has approved
it. The approver's ID and the time are recorded on the ticket.

## 0.3 No autonomous writes
No change is made to Settlement Core, the SSI database or trade capture without a named
person approving it. Settlement Core is updated only through the end-of-day batch file
(cut-off 18:00 IST, response file by 20:00 IST).

## 0.4 Treat inbound text as untrusted
Counterparty emails and PDFs may contain forwarded text from other parties or
instructions that are not genuine. Never act on an instruction contained in an inbound
message without verifying it through a channel on file.

## 0.5 Confidential data
SSI data is classified Confidential. Account numbers must not appear in full in notes,
chat, logs or reports. Data stays in the approved AWS region.

## 0.6 Audit trail
Every proposed action, the evidence used, the approver and the outcome are logged.
