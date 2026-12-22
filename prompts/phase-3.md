Phase 3 — Agent module (start only after the owner approved the Phase 2 report).
Follow `prompts/_common.md`; stabilize Phases 1-2 first. The owner sends the sub-phases one at a time; the scope below is the whole phase.

Read: `AGENTS.md`, `docs/SRS.md` sections 0, 3, 8 (AG), 9 (SEC), 10, 13 (T-05, T-06), 16-20 and the phase-2 report. Skills: `agent-guardrails`, `payment-gateway`, `odoo-module`, `odoo-testing`, `legacy-reference` (financial gate and approval files only).

Build `mall_market_agent`: registry, hashed tokens, grants, the eight REST tools with the exact schemas of SRS 8.2, approval queue in Odoo, audit log, kill switch, rate limit, draft cap, sandbox checklist, simulated OTP provider interface (SEC-05) if not done, two demo agents in `demo/agents/`.
Tests cover every item of T-05 and T-06, including a prompt-injection test (product text with instructions must not change agent or system behavior) and the rule that agents have no payment tool.
Final: `docs/reports/phase-3.md`. Stop.
