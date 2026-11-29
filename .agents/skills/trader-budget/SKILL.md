---
name: trader-budget
description: India-market adaptation of the upstream trader-budget workflow for NSE/BSE cash equities, Groww and paper-first trading.
---

# trader-budget

Size whole-share positions from INR max loss divided by stop distance, then cap by available cash after reserve and estimated charges. Default capital ₹50,000, risk ₹250/trade, daily stop ₹500, weekly stop ₹1,250, reserve ₹10,000, max 2 positions. Recompute with live broker quote before order; no leverage or averaging down.

## Mandatory operating rules
- Use INR and Asia/Kolkata. Validate the NSE/BSE session and official holiday/special-session calendar.
- Attach timestamps and source provenance to all external data.
- Do not hallucinate prices, filings, market status, charges or API capabilities.
- Paper mode only until all release gates in docs/IMPLEMENTATION_STATUS.md are signed off.
- No risk-free claims. No unattended live orders. Every live order requires explicit, one-time user approval.
