# Feature status

Kept current by the agent at the end of every sub-phase (SRS REL-09). Status values: `done`, `partial`, `scheduled`, `backlog`. The initial mapping below is the spec author's plan; the agent refines it after the Phase 1 inventory and the owner confirms.

| Requirement IDs | Feature | Planned phase | Status | Notes |
|---|---|---|---|---|
| ENV-01..05 | Odoo 20 + Docker environment, reference commands | 1 | partial | 1.13: seven addons install on fresh Odoo 20.0/PostgreSQL 18 throwaway Docker; 1.14: README clean-checkout sequence to a running Odoo 20 verified; Compose env/reference commands pending |
| CFG-01..04 | Policy parameters and policy service | 2 | scheduled |  |
| ACC-01..03 | Roles, isolation, dispatch/support limits | 2 | partial | 1.13: existing shop isolation/support assignment converted and tested; roles/limits in 2; agent roles in 3 |
| SM-01..SM-12, SM-20..25 | Order and line state machine | 2 | scheduled |  |
| DM-01..07 | Data model and per-module security | 1-3 | partial | 1.13: seven modules' security converted to Odoo 20 ir.access (64 permissions) and access-tested; full model work pending |
| BR-01..15 | Business rules | 2 | scheduled | BR-04 suggestions, BR-14 dashboards: simple versions |
| API-01..06 | Catalog REST API, shop pages, theming data | 2 | scheduled | 1.14: existing `/mall-market` public controllers hardened for anonymous access (active shop only, availability not exact stock, DB-filtered/limited search); SRS API routes and theming blocks data in 2, rendering in 4 |
| API-07..08 | React frontend demo and DOM-based verification | 4 | scheduled |  |
| AG-01..AG-31 | Agent connector, tools, approval queue, audit, kill switch, sandbox, demo agents | 3 | scheduled |  |
| SEC-01..03, SEC-06..07 | Least privilege, secrets, HTTPS in demo, support logging, personal data | 2-5 | scheduled | HTTPS demo config in 4 |
| SEC-04..05 | Customer login with simulated OTP | 3 | scheduled | used by checkout in 4 |
| ERR-01..06 | Errors and edge cases | 2 | scheduled |  |
| L10N-01..05 | Persian RTL, Jalali display, number format, bilingual sample data | 2 | scheduled | frontend side in 4 |
| OPS-01..03, OPS-05..06 | Single instance, cron jobs, notifications, logs | 2-3 | scheduled |  |
| OPS-04 | Performance measurements | 4 | scheduled |  |
| OPS-07 | Versioning, migrations, backups, release notes | 5 | scheduled | rollback doc maintained from 1 |
| PGW-01..08 | Payment provider interface, simulated provider, callback, live lock, contract tests | 2 | scheduled | frontend checkout in 4; NO real gateway module |
| REL, GIT, TL, QA, DEMO | Process requirements | all | partial | 1.0: delivery pipeline live (ignore rules, hooks, bootstrap rulesets/labels, PR merge/tag/pre-release flow, report + demo); 1.13: seven addons install cleanly on Odoo 20.0, 64 ir.access permissions, 9 in-Odoo tests + break checks pass, warnings cleaned; 1.14: README/addon status corrected, public catalog anonymous-access tests added, clean-checkout running demo documented; remaining Odoo tests/Compose env/demo script pending |
| LEG-01..04 | Legacy reference rules | 2-3 | scheduled |  |
