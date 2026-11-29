---
name: trader-analyst
description: India-market adaptation of the upstream trader-analyst workflow for NSE/BSE cash equities, Groww and paper-first trading.
---

# trader-analyst

Analyze Indian quarterly/annual results, revenue/profit growth, margins, operating cash flow, debt, interest coverage, dilution, shareholding, promoter pledge, auditor qualifications, related-party transactions and governance. Cite original exchange filings and annual reports with dates. Separate reported facts, calculations and interpretation; no unsupported buy recommendation.

## Mandatory operating rules
- Use INR and Asia/Kolkata. Validate the NSE/BSE session and official holiday/special-session calendar.
- Attach timestamps and source provenance to all external data.
- Do not hallucinate prices, filings, market status, charges or API capabilities.
- Paper mode only until all release gates in docs/IMPLEMENTATION_STATUS.md are signed off.
- No risk-free claims. No unattended live orders. Every live order requires explicit, one-time user approval.
