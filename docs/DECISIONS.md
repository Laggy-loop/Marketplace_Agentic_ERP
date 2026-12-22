# Decision log

Status: CONFIRMED = stated by the owner. ASSUMED = default chosen by the spec author to unblock work; implemented as a configurable setting; the owner confirms or changes it (no code change needed for settings).

| ID | Decision | Status |
|---|---|---|
| D-01 | Operator approval is required for ALL orders, not only agent-built ones (SM-02) | CONFIRMED |
| D-02 | OTP login is simulated in Alpha (SEC-05) | CONFIRMED |
| D-03 | All business-policy numbers are mall settings, changeable by the mall later (section 2) | CONFIRMED |
| D-04 | Frontend: React 18 + Vite + TypeScript (API-07) | Delegated to spec author |
| D-05 | Legacy references live outside tracked files in `private-refs/`, split by topic (LEG-01) | CONFIRMED |
| D-06 | Stock is reserved at simulated payment success (SM-01), before operator approval; failed payment creates no reservation, so no reservation timeout is needed | ASSUMED (resolves a conflict in the earlier draft) |
| D-07 | Settlement eligibility: order `delivered`, drafted `settlement_delay_days` after, at `settlement_time_local` | ASSUMED |
| D-08 | Fee base = shop goods total at the shop's own price, excluding shipping and mall-borne coupon cost; half-up rounding; net = gross - fee | ASSUMED |
| D-09 | Preparation deadline in elapsed hours from operator approval; whole non-working days push it forward 24 h each | ASSUMED |
| D-10 | Unapproved orders escalate after `approval_sla_hours`; never auto-approve, never auto-cancel | ASSUMED |
| D-11 | Penalty numbers (`penalty_score_step`, `penalty_deactivate_failures`, `penalty_deactivate_days`) are placeholders | ASSUMED |
| D-12 | `shipping_fee_toman` 50000, `agent_rate_limit_per_min` 60, `otp_ttl_seconds` 120, `otp_max_attempts` 5, `session_ttl_hours` 24 are placeholders | ASSUMED |
| D-13 | Month for penalty counting = calendar month in the mall's local (Jalali) calendar | ASSUMED |
| D-14 | Keep earlier state names (`confirmed_reserved` etc.) so existing Alpha 0.3 code is reused; differences found in code are reported, not silently renamed (SM-25) | ASSUMED |
| D-15 | Odoo runtime: Docker Compose, Odoo 20.0 Community + PostgreSQL 16+; Python 3.12+ | ASSUMED from Odoo 20 requirements |
| D-16 | Frontend tests use DOM/accessibility-text, not screenshots (the coding model may be text-only) | ASSUMED |
| D-17 | Payment gateway: Alpha 1.0 ships the connection capability (provider interface, simulated provider, safe callback, contract tests, live-mode lock) but no live gateway module and no real money. Owner to confirm whether a real gateway module must ship inside Alpha 1.0 | CONFIRMED: readiness only, no real connector in Alpha 1.0 |
| D-18 | Payment is confirmed at order finalization, before any fulfillment; both `paid` and operator approval are needed before `preparing` (PGW-07) | CONFIRMED |
| D-19 | Release naming: lines Alpha 1.0, 1.1, 1.2, 2.0; checkpoint tags `vN.M.0-alpha.K`; owner-approved last checkpoint is the GitHub release (REL-06) | CONFIRMED |
| D-20 | Stabilization first at every phase, scope frozen, bug vs scope-request rules (REL-03, REL-04) | CONFIRMED principle, definitions ASSUMED |
| D-21 | The OWNER defines every sub-phase, one message at a time; the agent never invents sub-phases; each ends with a demo and a stop (REL-07, DEMO-*) | CONFIRMED |
| D-22 | GitHub: `gh` CLI with a repo-scoped fine-grained token (Contents, Pull requests, Issues read/write; no admin); the agent merges its own PRs with merge commits after all gates; permanent tags and published pre-releases for rollback (GIT-*, REL-08) | CONFIRMED (merge and releases), token scope ASSUMED |
| D-23 | Self-installed skills: agent searches and proposes; text-only skills need one-click approval; scripts, MCP servers and plugins need explicit approval and pinned versions (TL-*) | ASSUMED (owner asked for self-install; approval gate added for supply-chain safety) |
| D-24 | Model fallback: DeepSeek V4.1 Flash primary; Meta Muse Ember via the Bynara router (`router.bynara.id`, OpenAI-compatible gateway per a third-party project) as replacement (setup in `owner-only/MODEL-SETUP.md`). Automatic switching needs a third-party plugin, otherwise manual | CONFIRMED choice, mechanism ASSUMED |
| D-25 | GitHub MCP server is NOT used; `gh` CLI is (less context for the model, finer shell permissions) | ASSUMED |
| D-26 | Repository is public now; hygiene gates run before every commit and push, history included (GIT-07) | CONFIRMED (public), gates ASSUMED |
| D-27 | Every phase ends with a runnable demo and a not-built-yet list (DEMO-*) | CONFIRMED |
| D-28 | Triage of reported items: BUG, NOT-YET (in scope, later phase, agent says so), OUT-OF-SCOPE (backlog) using `docs/FEATURE-STATUS.md` (REL-09) | CONFIRMED |
| D-29 | "MCP Agency" is the Agensi skill marketplace MCP (`agensi`): owner-approved, owner signs in, no purchases or credit spending without a yes, loaded skills are untrusted text and logged (TL-07) | CONFIRMED |
| D-30 | GitHub access: the owner does not want to work in GitHub, so the token gets the maximum practical scope for this one repository (Contents, PRs, Issues + Administration); Administration is used only by `scripts/github-bootstrap.sh`; the harness keeps denying settings/visibility/rulesets commands; token expires in 30-90 days | CONFIRMED (access level), safeguards ASSUMED |
