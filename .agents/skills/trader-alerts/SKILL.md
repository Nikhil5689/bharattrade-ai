---
name: trader-alerts
description: India-market adaptation of the upstream trader-alerts workflow for NSE/BSE cash equities, Groww and paper-first trading.
---

# trader-alerts

Create IST alerts for market open/close, price levels, planned stop/target, stale data, order status and MIS square-off deadline. Alerts are informational only; they do not claim to execute or guarantee an exit. Use official exchange holiday/special-session calendar and fail closed when calendar data is unknown.

## Mandatory operating rules
- Use INR and Asia/Kolkata. Validate the NSE/BSE session and official holiday/special-session calendar.
- Attach timestamps and source provenance to all external data.
- Do not hallucinate prices, filings, market status, charges or API capabilities.
- Paper mode only until all release gates in docs/IMPLEMENTATION_STATUS.md are signed off.
- No risk-free claims. No unattended live orders. Every live order requires explicit, one-time user approval.
