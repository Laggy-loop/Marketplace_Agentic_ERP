# Demo — Phase 1.13: Odoo 20 install compatibility

Version: `v1.0.0-alpha.2` (release line Alpha 1.0, checkpoint 2). Scope: T-01, ENV-01, ENV-04, DM-07, ACC-01, QA-01..04, REL-06/08, DEMO-01..05. Uses only fictional sample data already in the addons (e.g. shop "Moon Cosmetics", product "Lipstick") and throwaway Docker database; no real data, keys or gateway.

## One-command start (throwaway PostgreSQL + Odoo 20)

Run from the repository root in Git Bash (on Windows use `D:\Git\bin\bash.exe`); requires Docker. The Odoo image is the local mirror `docker.1ms.run/library/odoo:20.0` because the local proxy blocks Docker Hub; on a normal network use `odoo:20.0` or your reachable mirror.

```bash
docker network create mm-113-demo-net
docker run -d --name mm-113-demo-pg --network mm-113-demo-net \
  -e POSTGRES_USER=odoo -e POSTGRES_PASSWORD=odoo -e POSTGRES_DB=postgres \
  pgvector/pgvector:0.8.7-pg18-trixie
for i in $(seq 1 30); do docker exec mm-113-demo-pg pg_isready -U odoo && break; sleep 1; done
docker run --rm --name mm-113-demo-odoo --network mm-113-demo-net \
  -v "$PWD/addons:/mnt/extra-addons:ro" --entrypoint odoo \
  docker.1ms.run/library/odoo:20.0 server -d mm_113_demo \
  -i mall_market_core,mall_market_catalog,mall_market_order,mall_market_fulfillment,mall_market_payment,mall_market_inventory,mall_market_crm \
  --db_host=mm-113-demo-pg --db_port=5432 -r odoo -w odoo \
  --addons-path=/mnt/extra-addons,/usr/lib/python3/dist-packages/odoo/addons \
  --without-demo=true --stop-after-init --test-enable \
  --test-tags /mall_market_core,/mall_market_catalog,/mall_market_order,/mall_market_fulfillment,/mall_market_payment,/mall_market_inventory,/mall_market_crm \
  --log-level=test
```

Clean up the throwaway containers/network after the scenarios (use `-v` on the PostgreSQL container to remove its anonymous volume):

```bash
docker rm -f -v mm-113-demo-pg
docker network rm mm-113-demo-net
```

## Scenarios

### 1. Fresh install and warning-free log (T-01, ENV-01, ENV-04, QA-03)
Do: run the start block above.
Expect: exit code 0; log contains `odoo.modules.loading: Modules loaded.` and `odoo.tests.result: 0 failed, 0 error(s) of 11 tests when loading database 'mm_113_demo'` (9 new addon tests plus 2 built-in `web` post-install JS smoke tests selected by the runner). No `ERROR`/`CRITICAL` from the addons and no addon WARNING. The only warning allowed is Odoo's own `mail` module `markdown2 is not installed, markdown will not be rendered`.

### 2. Modules installed, sample data and access records (T-01, DM-07)
Do:
```bash
docker exec mm-113-demo-pg psql -U odoo -d mm_113_demo -t -A -F '|' \
  -c "select name,state from ir_module_module where name like 'mall_market_%' order by name;"
docker exec mm-113-demo-pg psql -U odoo -d mm_113_demo -t -A -F '|' \
  -c "select (select count(*) from mall_market_mall) as malls, (select count(*) from mall_market_shop) as shops, (select count(*) from mall_market_product) as products, (select count(*) from mall_market_shop_offer) as offers;"
docker exec mm-113-demo-pg psql -U odoo -d mm_113_demo -t -A \
  -c "select count(*) from ir_access a join ir_model m on m.id = a.model_id where m.model like 'mall.market.%';"
```
Expect: seven rows all `installed` (`mall_market_catalog`, `mall_market_core`, `mall_market_crm`, `mall_market_fulfillment`, `mall_market_inventory`, `mall_market_order`, `mall_market_payment`); sample counts `1|3|3|3`; `ir.access` count `64` (62 CSV rows + 2 XML permission domains). Fictional data only.

### 3. In-Odoo access and controller tests (DM-07, ACC-01, ENV-01, QA-01..03, QA-04 evidence)
Do: read the test output from the start block (to rerun, repeat the block with a new `-d` database name, e.g. `mm_113_demo2`).
Expect: all nine addon tests pass:
- Catalog: `test_ENV_01_catalog_jsonrpc_search_returns_matching_offer`, `test_ENV_01_catalog_jsonrpc_search_returns_empty_for_no_match`, `test_ENV_01_catalog_shop_page_renders_offer`.
- Core: `test_DM_07_shop_user_sees_only_own_shop`, `test_DM_07_operator_sees_all_and_unassigned_user_has_no_access`, `test_ACC_01_shop_user_writes_own_but_cannot_unlink`.
- CRM: `test_ACC_01_support_sees_only_assigned_cases`, `test_ACC_01_support_writes_assigned_case_but_cannot_create_or_unlink`, `test_DM_07_operator_sees_all_cases_and_unassigned_support_sees_none`.

Shop users see/read/write only their own linked shop, cannot unlink it or touch another shop; operators see all; users without a group have no access. Support users see/read/write only cases assigned to them and cannot create/unlink; operators see all; unassigned support users see none. For the break-check reproduction (temporary local domain change to `[(1,'=',1)]` in `addons/mall_market_core/security/groups.xml` or `addons/mall_market_crm/security/rules.xml`, run a fresh DB, then revert) see `docs/reports/phase-1.13.md` section 4: core breaks 2 of 5 tests, CRM breaks 3 of 5 tests. Do not leave edits in the working tree.

### 4. Catalog HTTP routes (ENV-01, QA-01)
Do: the `HttpCase` tests in scenario 1 exercise real HTTP through Odoo's test client: POST `/mall-market/search` (JSON-RPC) with `{"query": "lip"}` returns the matching "Lipstick" offer; `{"query": "no-such-product"}` returns `[]`; GET `/mall-market/shop/<id>` returns HTTP 200 HTML containing "Moon Cosmetics" and "Lipstick".
Expect: 3 catalog tests pass with the HTTP responses logged in the test output; the route uses `type="jsonrpc"` and the template uses `t-out` (no deprecation/QWeb warnings).

### 5. Published GitHub checkpoint (REL-06, REL-08, GIT-01..07)
Do:
```bash
gh release view v1.0.0-alpha.2 --repo Laggy-loop/Marketplace_Agentic_ERP \
  --json name,url,isDraft,isPrerelease,body
gh pr list --repo Laggy-loop/Marketplace_Agentic_ERP --state merged \
  --head phase-1.13-odoo20-compat --json number,url,mergeCommit,baseRefName
git fetch --tags
git cat-file -t v1.0.0-alpha.2
git rev-parse v1.0.0-alpha.2^{commit}
git show --no-patch v1.0.0-alpha.2
git log -1 --format='%P' v1.0.0-alpha.2^{commit}
gh api repos/Laggy-loop/Marketplace_Agentic_ERP/rulesets \
  --jq '.[] | "\(.name) target=\(.target) enforcement=\(.enforcement)"'
```
Expect: pre-release published (`isDraft=false`, `isPrerelease=true`), URL `https://github.com/Laggy-loop/Marketplace_Agentic_ERP/releases/tag/v1.0.0-alpha.2`, body contains this phase's report summary and the rollback line:
```
Rollback: code git checkout v1.0.0-alpha.2 or revert the PR merge commit; data none (alpha.1 had no working Odoo 20 database; recreate the throwaway demo DB); migration ran: no
```
The merged PR head is `phase-1.13-odoo20-compat` into `main` with a merge commit; `v1.0.0-alpha.2` is an annotated tag (`type` = `tag`) pointing at that merge commit (two parent SHAs); rulesets `mm-default-branch-protection` and `mm-release-tags-immutable` remain active. Tag and release are permanent; never delete or move them. `v1.0.0-alpha.1` remains unchanged.

Known history exception: `pre-push` runs `hygiene_check.sh --history` and still finds pre-existing wording in old public commit `f47d873` (tag `v0.3.0-alpha`) and removal diff `59e3828`. The owner approved a one-off `--no-verify` push for this sub-phase; staged and working-tree scans are clean. See `docs/reports/phase-1.13.md` sections 6 and 8.

## Not built yet

Copied from `docs/FEATURE-STATUS.md` (rows not complete after 1.13):

| Requirement IDs | Feature | Planned phase | Status / note |
|---|---|---|---|
| ENV-01..05 | Odoo 20 + Docker environment, reference commands | 1 | partial — 1.13: seven addons install on fresh Odoo 20.0/PostgreSQL 18 throwaway Docker; Compose env/reference commands pending |
| CFG-01..04 | Policy parameters and policy service | 2 | scheduled |
| ACC-01..03 | Roles, isolation, dispatch/support limits | 2 (agent roles in 3) | partial — 1.13: existing shop/case access converted and tested; roles/limits in phase 2 |
| SM-01..SM-12, SM-20..25 | Order and line state machine | 2 | scheduled |
| DM-01..07 | Data model and per-module security | 1-3 (inventory 1.1) | partial — 1.13: security of seven existing modules converted to Odoo 20 `ir.access`; full model work in phases 1-3 |
| BR-01..15 | Business rules | 2 | scheduled |
| API-01..06 | Catalog REST API, shop pages, theming data | 2 | scheduled |
| API-07..08 | React frontend demo and DOM-based verification | 4 | scheduled |
| AG-01..AG-31 | Agent connector, tools, approval queue, audit, kill switch, sandbox, demo agents | 3 | scheduled |
| SEC-01..03, SEC-06..07 | Least privilege, secrets, HTTPS in demo, support logging, personal data | 2-5 | scheduled |
| SEC-04..05 | Customer login with simulated OTP | 3 | scheduled |
| ERR-01..06 | Errors and edge cases | 2 | scheduled |
| L10N-01..05 | Persian RTL, Jalali display, number format, bilingual sample data | 2 | scheduled |
| OPS-01..03, OPS-05..06 | Single instance, cron jobs, notifications, logs | 2-3 | scheduled |
| OPS-04 | Performance measurements | 4 | scheduled |
| OPS-07 | Versioning, migrations, backups, release notes | 5 | scheduled; rollback doc maintained from 1 |
| PGW-01..08 | Payment provider interface, simulated provider, callback, live lock, contract tests | 2 | scheduled; NO real gateway module |
| REL, GIT, TL, QA, DEMO | Process requirements | all | partial — 1.0 delivery pipeline live; 1.13 addon install/tests/break checks done; remaining Odoo tests/Compose/demo script pending |
| LEG-01..04 | Legacy reference rules | 2-3 | scheduled |

No full feature demo, frontend, customer login or real gateway exists yet; sub-phases 1.1 (inventory) and 1.2 (environment) remain pending, and the full Phase 1 demo is `docs/demo/phase-1.md` later.
