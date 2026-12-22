---
name: payment-gateway
description: Gateway-ready payment layer rules: provider interface, simulated provider, callback safety, live-mode lock, payment confirmation at order finalization. Use for anything touching payment, checkout, callbacks or refunds.
---
Read SRS section 20 (PGW-*) and SM-01, SM-02, SM-04.
- All payment goes through the provider interface (`initiate`, `verify`, refund status). The simulated provider is the only provider in Alpha and the flow has no bypass.
- Never trust status or amount from the browser or callback body. Call `verify` server-side, compare the amount with the server-side order total in integer Toman, handle replays idempotently, send mismatches to `review`.
- Credentials only from environment variables. `payment_live_enabled` stays false; a live provider refuses to start otherwise. Never write a real gateway key, merchant id or provider name into code, tests, docs or logs.
- Payment confirmation happens at order finalization, before fulfillment: `paid` and operator approval are both required before `preparing`. Settlement is later and separate.
- Core and order modules know payment status only, never provider internals. A real gateway is a separate `mall_market_payment_<provider>` module; do not start one without an owner decision.
- Every provider, including `simulated`, must pass the shared contract test mixin (PGW-08).
- Agents have no payment tool. No payment, settlement or refund executes without a named human approval.
