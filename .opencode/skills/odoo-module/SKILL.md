---
name: odoo-module
description: Build or fix Odoo 20.0 Community addons for Mall Market. Use for manifests, models, views, security groups, access rights, record rules, cron jobs, controllers, and install errors.
---
- Target Odoo 20.0 Community only. Before using any Odoo API, confirm it in Odoo 20 docs (context7) or in the Odoo 20.0 source. Do not rely on memory of Odoo 16-18; names and view syntax changed across versions.
- Odoo 20 needs Python 3.12+ and PostgreSQL 16+.
- Prefix models `mall.market.`; field names English; labels bilingual (Persian default).
- Each module owns its models. Cross-module access goes through defined methods, never direct table access. ORM only, no SQL. One-way dependency toward `mall_market_core`.
- Security ships with every model: groups, `ir.model.access.csv`, record rules. Default no access. Shop-owned records carry `shop_id` and a record rule.
- Money fields are integer Toman (`fields.Integer` or monetary-free integer). Never float.
- Policy numbers come from the policy service in core (SRS section 2). Never literals.
- Background work uses `ir.cron`, not user requests.
- Fixing install errors: smallest diff. Read the full traceback, fix the first error only, reinstall, repeat. Record each error and fix for the report.
- Do not refactor working logic and do not add features during install-proof work.
