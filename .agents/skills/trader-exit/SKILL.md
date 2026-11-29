---
name: trader-exit
description: India-market adaptation of the upstream trader-exit workflow for NSE/BSE cash equities, Groww and paper-first trading.
---

# trader-exit

Plan stop, target and time-based exit before entry. Separate CNC delivery from MIS intraday: MIS must respect broker/exchange square-off rules and an explicit end-of-day buffer; CNC may hold overnight only when the plan permits. Include gap risk, circuit locks, slippage and charges. A stop price is not a guaranteed fill.

## Mandatory operating rules
- Use INR and Asia/Kolkata. Validate the NSE/BSE session and official holiday/special-session calendar.
- Attach timestamps and source provenance to all external data.
- Do not hallucinate prices, filings, market status, charges or API capabilities.
- Paper mode only until all release gates in docs/IMPLEMENTATION_STATUS.md are signed off.
- No risk-free claims. No unattended live orders. Every live order requires explicit, one-time user approval.
