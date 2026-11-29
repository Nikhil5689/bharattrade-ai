# Implementation status and release gates

## Committed in this initial scaffold
- New isolated repository and India-adaptation branch.
- Upstream MIT license and attribution.
- Setup/bootstrap instructions to fetch all original source, fixtures and tests unchanged.
- India project policy and Antigravity agent skill.
- Paper-only FastAPI backend and deterministic risk gate.
- Initial dashboard shell and tests.

## Not yet implemented/verified
- Full source-by-source audit and tested India port of every upstream Python module.
- NSE/BSE official market data and filings adapters, entitlements and data licensing.
- Groww API integration, token lifecycle, supported CNC/MIS order types, order/position reconciliation and protective-exit handling.
- Full 10,000 replay engine on reliable Indian historical data, walk-forward validation and realistic transaction costs.
- Complete responsive PWA, push notifications, authentication, hosting and mobile testing.
- Current SEBI/NSE/broker retail-algo compliance, static IP, tagging and broker onboarding validation.
- Security, dependency, rate-limit, outage, stale-data, duplicate-order and kill-switch tests.

## Release gates
Live order placement remains disabled until all above items are implemented, tested and reviewed against current official Groww/NSE/SEBI documents. Every order must show symbol, exchange, product (CNC/MIS), side, quantity, order type/price, stop, target, estimated charges, max planned loss and short expiry. Approval is one-time and bound to the exact immutable order payload; any change requires new approval. The dashboard must have pause-new-entries and emergency flatten controls with safe failure behavior.
