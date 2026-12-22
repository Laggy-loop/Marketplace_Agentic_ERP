Phase 1 of Mall Market ERP (repo Marketplace_Agentic_ERP, current state Alpha 0.3).
First follow `prompts/_common.md` (A preflight, B plan and ask, then C-F). Phase 1 has nothing to stabilize. The owner will send each sub-phase as a separate message; the list below is the DEFAULT task list for orientation only, and the owner's sub-phase messages decide what you do and in which order.

Read: `AGENTS.md`, repo `README.md`, `docs/PRD.md`, `docs/SRS.md` sections 0, 1 (ENV), 5 (DM), 13 (T-01), 14, 16-19. Do NOT read `private-refs/` in this phase.

TASK (Phase 1 only): prove a clean install of the seven existing addons on Odoo 20.0 Community and set up the delivery pipeline.
Existing addons (reuse, do not recreate): mall_market_core, mall_market_catalog, mall_market_order, mall_market_fulfillment, mall_market_payment, mall_market_inventory, mall_market_crm.

Default task list (orientation only):
- 1.0 Delivery pipeline: commit this package from the local working copy on a branch (the owner only copies the files locally); run `bash scripts/github-bootstrap.sh` (dry-run), show the owner, then `--apply` after approval; confirm `origin` points to the owner's repo, branch/PR/tag/draft-release flow works with a first tiny PR (CHANGELOG entry), merge, tag and pre-release; labels exist (`bug`, `scope-request`, `phase-1`..`phase-5`), hygiene hook installed.
- 1.1 Inventory (read-only): addons, models, Python line counts, tests, Docker Compose presence; compare order state names with SRS section 4 and payment code with SRS section 20; report differences, change nothing.
- 1.2 Environment: Docker Compose with Odoo 20.0 Community + PostgreSQL 16+ in `deploy/`, `.env.example`, `.gitignore` additions from `gitignore.additions`. Environment files only.
- 1.3 Install all seven addons on a fresh database (skill odoo-testing); fix only blocking install/runtime errors, smallest diffs (skill odoo-module). No refactors, no features.
- 1.4 Run existing pure-logic and in-Odoo tests; keep green. Write no new feature tests; if no in-Odoo tests exist, say so and propose them for Phase 2.
Also create `docs/FEATURE-STATUS.md` refinement from the inventory (the spec author's initial mapping is already there), and a first demo `docs/demo/phase-1.md` (install the seven addons, log in, see the modules). Final report: `docs/reports/phase-1.md` with hygiene `--history` output.
Hard boundaries: no real data, no secrets, no legacy brand/domain terms, no real payment gateway or keys, no new features.
