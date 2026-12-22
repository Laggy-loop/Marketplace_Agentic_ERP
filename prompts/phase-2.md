Phase 2 — End-to-end flow (start only after the owner approved the Phase 1 report).
Follow `prompts/_common.md` fully. Stabilization of Phase 1 (full install + test re-run, open `bug` issues) comes first in every sub-phase. The owner sends the sub-phases one at a time; the scope below is the whole phase, not a to-do list to run without being told.

Read: `AGENTS.md`, `docs/SRS.md` sections 0, 2 (CFG), 3, 4 (SM), 5, 6 (BR), 10, 11, 13, 16-20 and the phase-1 report. Skills: `mall-market-rules`, `payment-gateway`, `odoo-module`, `odoo-testing`, `persian-rtl-jalali`, `legacy-reference`.

Goal: the flow in SRS T-02 works inside Odoo with no manual mid-flow step: basket from 3+ shops -> allocation with ranked replacements -> simulated payment through the provider interface and reservation (SM-01) -> operator approval and payment confirmation at order finalization (SM-02, PGW-07) -> shop handovers -> consolidation and free unified shipping -> daily settlement with fee, operator + shopkeeper approvals -> `settled`.

Scope: policy fields and policy service (section 2) with change log; missing transitions; deadline job (CFG-03) and replacement proposal; approval-SLA escalation; penalty job; settlement job; payment provider interface with the `simulated` provider, callback endpoint, live-mode lock, contract test mixin (section 20); Jalali display layer; bilingual fictional sample data; in-Odoo tests for T-02, T-03, T-04, T-10.
Legacy references: only the files your plan names, through `private-refs/legacy/INDEX.md`.
Do NOT build the agent connector, the frontend, a real gateway module, or real payments. Do not rewrite working Alpha 0.3 logic.
Final: `docs/reports/phase-2.md` (include the Jalali library choice). Stop.
