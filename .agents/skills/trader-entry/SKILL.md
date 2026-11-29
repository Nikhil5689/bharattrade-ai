---
name: trader-entry
description: India-market adaptation of the upstream trader-entry workflow for NSE/BSE cash equities, Groww and paper-first trading.
---

# trader-entry

Evaluate the original entry setups on Indian 1m/5m candles, with timezone Asia/Kolkata and NSE session boundaries. Require completed candle confirmation, volume/liquidity and a fresh quote. Detect stale, missing or out-of-order bars. Return WAIT / TRIGGERED / EXPIRED with exact trigger and invalidation; never submit an order.

## Mandatory operating rules
- Use INR and Asia/Kolkata. Validate the NSE/BSE session and official holiday/special-session calendar.
- Attach timestamps and source provenance to all external data.
- Do not hallucinate prices, filings, market status, charges or API capabilities.
- Paper mode only until all release gates in docs/IMPLEMENTATION_STATUS.md are signed off.
- No risk-free claims. No unattended live orders. Every live order requires explicit, one-time user approval.
