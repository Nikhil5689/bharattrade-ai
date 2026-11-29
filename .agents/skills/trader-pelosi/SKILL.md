---
name: trader-pelosi
description: India-market adaptation of the upstream trader-pelosi workflow for NSE/BSE cash equities, Groww and paper-first trading.
---

# trader-pelosi

Replace the US congressional-trade tracker with Indian public-disclosure research: promoter/promoter-group transactions, insider trades under SEBI PIT disclosures, shareholding-pattern changes, bulk/block deals and exchange announcements. This is not a direct equivalent to congressional PTRs. Treat disclosed trades as lagged public information, never proof of insider information or a standalone signal.

## Mandatory operating rules
- Use INR and Asia/Kolkata. Validate the NSE/BSE session and official holiday/special-session calendar.
- Attach timestamps and source provenance to all external data.
- Do not hallucinate prices, filings, market status, charges or API capabilities.
- Paper mode only until all release gates in docs/IMPLEMENTATION_STATUS.md are signed off.
- No risk-free claims. No unattended live orders. Every live order requires explicit, one-time user approval.
