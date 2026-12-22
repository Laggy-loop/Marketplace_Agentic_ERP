---
name: odoo-testing
description: Install Mall Market addons on a fresh Odoo 20 database and run tests inside Odoo with Docker Compose. Use for Phase 1 install proof and any time tests must run in Odoo.
---
- Always use a throwaway database for install proof and tests; never one holding demo data. Drop it afterwards.
- Verify flags first: `docker compose run --rm odoo odoo --help | grep -E "test|stop-after|init"`.
- Fresh install: `docker compose run --rm odoo odoo -d mm_fresh -i mall_market_core,mall_market_catalog,... --stop-after-init`. Install in dependency order, or all at once and read the log top to bottom.
- Tests inside Odoo: add `--test-enable --test-tags /<module_name>` to the same command. Test classes extend `odoo.tests.common.TransactionCase` (or `HttpCase` for controllers) and are tagged `post_install`, `-at_install` when they need all modules loaded.
- Read results from the log: grep for `ERROR`, `CRITICAL`, `FAIL`, and the final test summary line. A silent run is not a pass; confirm the number of tests run.
- Pure-logic tests in the repo-level `tests/` run directly with Python; run both kinds and report both.
- Report: exact commands used, log excerpts of every error, tests run/passed/failed. Say what you could not verify.
