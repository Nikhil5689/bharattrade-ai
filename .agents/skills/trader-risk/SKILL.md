---
name: trader-risk
description: India-market adaptation of the upstream trader-risk workflow for NSE/BSE cash equities, Groww and paper-first trading.
---

# trader-risk

Hard gate every proposed order. Check cash-only funds, stop direction, max loss per trade, daily/weekly loss, max positions, reward:risk, liquidity, stale quote, surveillance flags, duplicate order, market session and CNC/MIS validity. Default paper mode. Reject any missing data or failed rule; no LLM override.

## Mandatory operating rules
- Use INR and Asia/Kolkata. Validate the NSE/BSE session and official holiday/special-session calendar.
- Attach timestamps and source provenance to all external data.
- Do not hallucinate prices, filings, market status, charges or API capabilities.
- Paper mode only until all release gates in docs/IMPLEMENTATION_STATUS.md are signed off.
- No risk-free claims. No unattended live orders. Every live order requires explicit, one-time user approval.
