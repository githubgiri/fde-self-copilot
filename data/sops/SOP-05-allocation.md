# SOP-05 Missing or wrong allocation

> SYNTHETIC: Northbridge Securities ops wiki (training data pack). Not a real procedure.

Owner: Settlement Operations · Version 2.4 · Classification: Internal

## 5.1 Purpose
A block trade is booked as one order and must then be split (allocated) across client
sub-accounts. A break occurs when the split is missing, does not add up to the block,
or does not match the counterparty's allocation.

## 5.2 Check the arithmetic first
1. Retrieve the block trade and the allocation file.
2. Sum the allocated quantities. If the sum differs from the block quantity, the break is
   a missing allocation. This check is a rule; no judgement is needed.
3. Compare each sub-account and quantity with the counterparty's allocation confirmation.

## 5.3 Missing allocation
1. Ask the front office or the fund manager for the missing allocation.
2. Do not create allocations yourself. Allocation instructions come from the client or
   the portfolio manager.

## 5.4 Wrong allocation
1. If the counterparty's split differs from ours, establish which is correct from the
   original client instruction.
2. If a fund manager sends a late change by email, the change must be confirmed through
   the order management system before rebooking.
3. A rebooking needs the approval of the senior analyst.

## 5.5 Messages
Any message to a counterparty or client about an allocation is drafted, then approved by a
second person before it is sent (SOP-00 0.2).

## 5.6 Escalate and close
Escalate if the allocation is not received by 15:00 IST on settlement date minus one.
Close when the allocation is matched on both sides. Root cause codes: ALLOC-MISSING,
ALLOC-SPLIT, ALLOC-LATE-CHANGE.
