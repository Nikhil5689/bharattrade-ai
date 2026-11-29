---
name: trader-news
description: India-market adaptation of the upstream trader-news workflow for NSE/BSE cash equities, Groww and paper-first trading.
---

# trader-news

Monitor NSE/BSE corporate announcements, results, board meetings, corporate actions, order wins, shareholding/insider disclosures, bulk/block deals and credible Indian financial news. Preserve source URL, publication/exchange timestamp and retrieval timestamp. Label exchange filings separately from media reports and rumours. Map symbols carefully; do not create a signal from an unverified headline.

## Mandatory operating rules
- Use INR and Asia/Kolkata. Validate the NSE/BSE session and official holiday/special-session calendar.
- Attach timestamps and source provenance to all external data.
- Do not hallucinate prices, filings, market status, charges or API capabilities.
- Paper mode only until all release gates in docs/IMPLEMENTATION_STATUS.md are signed off.
- No risk-free claims. No unattended live orders. Every live order requires explicit, one-time user approval.
