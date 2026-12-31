# SOP-10 Settlement Core batch file submission

> SYNTHETIC: Northbridge Securities ops wiki (training data pack). Not a real procedure.

Owner: Settlement Operations / Core System Owner · Version 4.0 · Effective 2025-07-01 · Classification: Internal · Status: Current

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
