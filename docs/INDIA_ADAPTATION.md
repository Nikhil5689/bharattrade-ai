# India market adaptation map

| Upstream module | India adaptation |
|---|---|
| trader-scanner | NSE cash universe, liquid fundamental quality filters, circuits, ASM/GSM, price-volume and technical setups |
| trader-news | NSE/BSE corporate announcements, results, exchange filings, credible news, timestamped sources |
| trader-entry | 1m/5m candle entry confirmation using IST session boundaries |
| trader-exit | CNC/MIS-specific stops, targets, EOD policy and gap/slippage handling |
| trader-timemachine | 10,000 seeded replay paths plus historical setup occurrences; India charges and walk-forward validation |
| trader-risk | INR risk limits, cash-only, daily/weekly loss locks, stale data and surveillance blocks |
| trader-budget | quantity from stop distance, available cash, charges and ₹ reserve |
| trader-broker | Groww adapter; PAPER default; human approval for each live order |
| trader-alerts | IST alerts, exchange calendar, price/stop/target and stale feed alerts |
| trader-analyst | Indian quarterly results, balance sheet, cash flow, debt, pledging, governance |
| trader-pelosi | no direct Indian congressional PTR equivalent; adapt to promoter/insider disclosures, shareholding, bulk/block deals |

Never assume Yahoo Finance is execution-grade or an official NSE data source. Do not fabricate exchange data. Confirm source permissions and current API terms.
