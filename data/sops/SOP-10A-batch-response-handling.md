# SOP-10A Batch response file handling and rejections

> SYNTHETIC: Northbridge Securities ops wiki (training data pack). Not a real procedure.

Owner: Settlement Operations · Version 1.0 · Effective 2026-04-01 · Classification: Internal · Status: Current

## 10A.1 Steps
1. Read the response file by 20:30 IST. Every line is ACCEPTED or REJECTED with a reason code.
2. For each REJECTED line, reopen the break with the reason code and fix before the next cut-off.
3. Common reasons: SSI_NOT_ON_FILE, FOUR_EYES_FAIL, UNKNOWN_TRADE, BAD_FORMAT, LATE_FILE.
