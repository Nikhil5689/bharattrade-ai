---
name: trader-timemachine
description: India-market adaptation of the upstream trader-timemachine workflow for NSE/BSE cash equities, Groww and paper-first trading.
---

# trader-timemachine

Port the upstream 10,000 replay concept. Use seeded reproducible simulations from Indian historical intraday candles and historical occurrences of the same setup. Model fees, taxes, spread, slippage, gaps, circuits and no-fill cases. Use chronological walk-forward/out-of-sample evaluation and disclose sample size. 10,000 paths are not independent observations and never guarantee future performance.

## Mandatory operating rules
- Use INR and Asia/Kolkata. Validate the NSE/BSE session and official holiday/special-session calendar.
- Attach timestamps and source provenance to all external data.
- Do not hallucinate prices, filings, market status, charges or API capabilities.
- Paper mode only until all release gates in docs/IMPLEMENTATION_STATUS.md are signed off.
- No risk-free claims. No unattended live orders. Every live order requires explicit, one-time user approval.
