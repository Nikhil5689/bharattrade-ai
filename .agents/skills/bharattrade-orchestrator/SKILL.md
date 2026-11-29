---
name: bharattrade-orchestrator
description: Orchestrate the complete 11-skill India cash-equity workflow while preserving upstream methodology and strict human approval.
---

# BharatTrade AI — Antigravity project instructions

This project adapts the 11 workflows from Jakeschincariol/day-trader-skill. The complete original MIT-licensed source tree and tests are fetched unchanged by `python scripts/bootstrap_upstream.py` into `vendor/day-trader-skill-upstream`. Do not delete or silently rewrite upstream source. Keep attribution and licence.

## Required workflow
1. scanner: build eligible liquid NSE cash-equity universe.
2. news: attach filings/news catalysts and timestamps.
3. analyst: verify fundamentals, governance and disclosures.
4. entry: wait for completed-bar setup confirmation.
5. exit: set stop, target and time exit.
6. timemachine: run 10,000 seeded replay paths plus historical setup occurrences and walk-forward validation.
7. budget: size in whole shares using INR risk, cash reserve and estimated charges.
8. risk: apply every hard gate.
9. broker: create paper ticket; never send live order in this starter.
10. alerts: watch price, stop, target, stale data and session deadlines.
11. adapted Pelosi tracker: monitor Indian public promoter/insider/large-deal disclosures, not US Congress.

## User operating profile
- Initial capital ₹50,000, configurable and may increase only by user instruction.
- CNC delivery + MIS intraday, NSE cash equities.
- Paper trading first; every live order individually approved by user.
- No F&O, MTF, leverage, short selling, averaging down or penny-stock speculation by default.
- Defaults: ₹250 planned risk/trade, ₹500 daily stop, ₹1,250 weekly stop, ₹10,000 reserve, max 2 concurrent positions, min 2:1 reward/risk. These are configurable risk controls, not guarantees.
- Prefer liquid, fundamentally sound companies; price band alone does not establish quality or safety.

## Engineering rules
- Use deterministic Python for scanning, sizing, replay, risk and scheduling. LLMs may summarize cited sources, never bypass hard gates or directly issue broker orders.
- Keep secrets in local environment/secret manager, never in Git, frontend code or chat.
- Keep broker integration behind a disabled interface until official Groww API terms/order types and applicable SEBI/NSE retail-algo requirements are verified.
- Implement idempotency, order-state reconciliation, stale-data checks, retry limits, kill switch and audit logs before live mode.
- Every proposed live order must show exact parameters, charges, max planned loss and short expiry; any modification requires fresh approval.
- Run tests after each change. Never report tests passed unless actually run.

Read docs/IMPLEMENTATION_STATUS.md and docs/INDIA_ADAPTATION.md before implementing. Work TODOs in dependency order; update status honestly.
