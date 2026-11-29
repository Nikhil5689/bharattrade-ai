# BharatTrade AI 🇮🇳

India-market adaptation of [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill), preserving the original 11-skill workflow and MIT attribution while replacing US-market assumptions with Indian-market research, NSE/BSE conventions and Groww integration.

## IMPORTANT STATUS
This repository is being assembled in stages. The initial commit is the project scaffold, not a verified, production-ready trading bot. Live order placement is disabled. Paper mode and explicit approval for every live order are mandatory. Never commit API credentials.

## Operating profile
- Initial capital: ₹50,000 (configurable/increasable).
- Products: NSE cash CNC delivery and MIS intraday; no F&O, MTF, leverage or short selling by default.
- Broker target: Groww Trading API, subject to current official API/terms verification.
- Execution: extensive paper testing first; after release gates, every individual live order requires fresh approval in the dashboard.
- Universe: liquid, established companies with fundamentals/event checks; avoid illiquid/penny-stock speculation. A price band is not a measure of safety.
- Dashboard: responsive web app/PWA for phone and desktop.
- All timestamps: Asia/Kolkata. Normal NSE session 09:15–15:30 IST; verify exchange holiday/special-session notices dynamically.

## Original 11 skills preserved as project modules
1. trader-scanner — universe and technical setup scanning.
2. trader-news — exchange filings and market-moving news.
3. trader-entry — bar-by-bar entry timing.
4. trader-exit — stop/target/exit planning.
5. trader-timemachine — historical replay and 10,000-path simulation.
6. trader-risk — hard risk, cash, liquidity and loss-limit checks.
7. trader-budget — position sizing and capital allocation.
8. trader-broker — broker ticket, paper execution and approval gate.
9. trader-alerts — price, stop, target and session alerts.
10. trader-analyst — earnings/fundamental analysis.
11. trader-pelosi — adapted to Indian promoter/insider disclosures, bulk/block deals and shareholding filings; there is no direct Indian equivalent to US congressional PTRs.

## Antigravity setup (Windows)
1. Install Python 3.11+ and Node.js 20+.
2. Clone this repo and open the folder in Google Antigravity.
3. Follow `docs/ANTIGRAVITY_SETUP.md`.
4. Create a local `.env` from `.env.example`; do not paste secrets into chat or commit them.
5. Run the paper-mode checks and tests before connecting any broker account.

## Safety policy
No trade is risk-free. Stops can gap, slip or fail due to halts, liquidity, outages or rejected orders. A 10,000 replay is a stress-test, not a guarantee or 10,000 independent market observations. LLMs may summarize source-grounded research but must not bypass deterministic risk checks or silently place trades. Every live order must show symbol, exchange, CNC/MIS, side, quantity, price type/limit, stop, target, estimated charges, maximum planned loss and expiry; approval is one-time and invalidated by any parameter change.

## Upstream licence and attribution
Original code and skill content are from Jake Schincariol's day-trader-skill project and are distributed under the MIT License. See `LICENSE` and `UPSTREAM_ATTRIBUTION.md`. Indian-market adaptations are separately identified.

## Roadmap
See `docs/IMPLEMENTATION_STATUS.md`. Broker connection, data entitlement checks, India-specific tests, full replay engine, dashboard, security and regulatory validation must be completed before live use.
