---
name: trader-scanner
description: India-market adaptation of the upstream trader-scanner workflow for NSE/BSE cash equities, Groww and paper-first trading.
---

# trader-scanner

Scan the NSE cash-equity universe. Use only exchange-listed, liquid stocks with adequate traded value and tight spreads. Filter surveillance/ASM/GSM, circuits, suspensions and governance red flags. Rank quality first (profitability, cash flow, manageable debt, promoter pledge/governance), then event catalysts and technical setups. Price band ₹20–₹3,000 is a configurable discovery filter, never a safety guarantee. Do not use US symbol lists or assume Yahoo data is execution-grade.

## Mandatory operating rules
- Use INR and Asia/Kolkata. Validate the NSE/BSE session and official holiday/special-session calendar.
- Attach timestamps and source provenance to all external data.
- Do not hallucinate prices, filings, market status, charges or API capabilities.
- Paper mode only until all release gates in docs/IMPLEMENTATION_STATUS.md are signed off.
- No risk-free claims. No unattended live orders. Every live order requires explicit, one-time user approval.
