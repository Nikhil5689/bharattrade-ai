---
name: trader-broker
description: India-market adaptation of the upstream trader-broker workflow for NSE/BSE cash equities, Groww and paper-first trading.
---

# trader-broker

Broker target is Groww Trading API. Begin paper-only and read-only. Verify official current docs, scopes, tokens, allowed IPs, rate limits, order types and CNC/MIS exit support. Every future live order requires fresh approval for exact exchange, symbol, side, product, quantity, price/type, stop, target, estimated charges, max loss and expiry. Any parameter change invalidates approval. Never place unattended orders.

## Mandatory operating rules
- Use INR and Asia/Kolkata. Validate the NSE/BSE session and official holiday/special-session calendar.
- Attach timestamps and source provenance to all external data.
- Do not hallucinate prices, filings, market status, charges or API capabilities.
- Paper mode only until all release gates in docs/IMPLEMENTATION_STATUS.md are signed off.
- No risk-free claims. No unattended live orders. Every live order requires explicit, one-time user approval.
