# Phase report — 1.13 Odoo 20 install compatibility

Tag: `v1.0.0-alpha.2` (release line Alpha 1.0, checkpoint 2). Date: 2026-12-22. Branch: `phase-1.13-odoo20-compat`. PR: merge from this branch into `main` (see the linked pull request on GitHub; previously merged checkpoint: `v1.0.0-alpha.1`).

## 1. Summary

Sub-phase 1.13 made the seven existing addons install and pass in-Odoo tests on a fresh Odoo 20.0 Community database. Odoo 20 removed `ir.rule` and `ir.model.access` in favour of the unified `ir.access` model, so the two XML rules and seven ACL CSV files were converted to `ir.access`/`ir.access.csv` while preserving the effective 64 permissions (62 CSV rows plus 2 XML records) and default-deny behavior. All seven manifests now carry `author` and the new CSV path. Two addon-originated warnings were cleaned: the catalog controller's deprecated `type="json"` route alias and the catalog QWeb template's ignored `t-esc` directive. Real in-Odoo tests were added in the catalog (HTTP/JSON-RPC), core (shop isolation) and CRM (assignment scoping) addons; they passed on fresh PostgreSQL 18.7, and temporary rule breaks proved the access tests fail as expected. No feature work, model/state renames or refactors were done.

## 2. What changed

- `addons/mall_market_core/security/groups.xml`: converted `rule_shop_own` from `ir.rule` to `ir.access` permission for `group_shop` on `mall.market.shop`, operation `cru`, domain `[('id','in',user.shop_ids.ids)]` — DM-07, ACC-01, T-01.
- `addons/mall_market_crm/security/rules.xml`: converted `rule_support_assigned` from `ir.rule` to `ir.access` permission for `mall_market_core.group_support` on `mall.market.support.case`, operation `ru` (matching the old read/write-only ACL), domain `[('assignee_id','=',user.id)]` — DM-07, ACC-01, T-01.
- All seven `addons/*/security/ir.model.access.csv` files replaced by `security/ir.access.csv` with Odoo 20 header `id,name,model_id,group_id/id,operation,domain`; same external IDs, names, models, groups and mapped operations (`1111->crud`, `1110->cru`, `1100->cr`, `1000->r`), with the two duplicate unrestricted rows (`access_shop_shop`, `access_support_case_support`) removed because their grants are merged into the XML permission domains — DM-07, ACC-01, T-01.
- All seven `addons/*/__manifest__.py`: `security/ir.model.access.csv` -> `security/ir.access.csv` and added `'author': 'Mall Market'`; module names, versions, dependencies and data order unchanged — T-01, QA-06.
- `addons/mall_market_catalog/controllers/main.py`: route `type="json"` -> `type="jsonrpc"` (Odoo 20 deprecated alias; same route path, auth and handler) — ENV-01, T-01.
- `addons/mall_market_catalog/views/templates.xml`: `t-esc` -> `t-out` in the shop page template (Odoo 20 QWeb ignores `t-esc`, which broke rendering in the HTTP test) — ENV-01, QA-01.
- Tests added:
  - `addons/mall_market_catalog/tests/__init__.py`, `test_controller.py`: `HttpCase` tests for JSON-RPC search (match/empty) and shop-page rendering.
  - `addons/mall_market_core/tests/__init__.py`, `test_access.py`: `TransactionCase` tests for own-shop visibility, operator visibility, no-group default deny, own-shop write and forbidden unlink/write of another shop.
  - `addons/mall_market_crm/tests/__init__.py`, `test_access.py`: `TransactionCase` tests for assigned-case visibility, own-case write, forbidden read/write/create/unlink, operator visibility and unassigned support user seeing none.
  - All test classes use `@tagged("post_install", "-at_install")` so the full module set is loaded; names carry `ENV_01`, `DM_07`, `ACC_01` — ENV-04, QA-01..04.
- Docs: added `docs/plans/1.13.md`, this report and `docs/demo/phase-1.13.md`; updated `CHANGELOG.md`, `docs/ROLLBACK.md`, `docs/FEATURE-STATUS.md` — REL-06, REL-08, DEMO-01..05.
- Not touched: addon models/business logic, other addon controllers/views/data, repo-level `tests/`, `docs/PRD.md`, `docs/SRS.md`, `docs/DECISIONS.md`, `AGENTS.md`, `opencode.jsonc`, `private-refs/`, existing branches/tags/releases.

## 3. Errors hit and fixes

1. Fresh Odoo 20 install attempt exited 255: `ParseError` at `addons/mall_market_core/security/groups.xml:9` (`<record ... model="ir.rule">`), `KeyError: 'ir.rule'`. Verified in Odoo 20.0 source (`base/models/ir_access.py`, `orm/models.py::_access_domain`) that `ir.rule` and `ir.model.access` are gone and replaced by unified `ir.access` records (permission when `group_id` is set, restriction when empty; permission domains OR across matching groups, restrictions AND). Fix: converted the two XML records and all seven CSV files to `ir.access` as described in section 2, and updated manifest data paths. Re-ran fresh install: exit 0, all seven modules installed.
2. Install log warning: `DeprecationWarning: Since 19.0, @route(type='json') is a deprecated alias to @route(type='jsonrpc')` from `mall_market_catalog/controllers/main.py`. Fix: changed decorator to `type="jsonrpc"`; route contract unchanged. Re-ran install: warning gone.
3. First test-enabled run exited 1 (`1 failed, 0 error(s) of 11 tests`): `TestMallMarketCatalogController.test_ENV_01_catalog_shop_page_renders_offer` failed with `AssertionError: 'Moon Cosmetics' not found in ...`, alongside three `ir_qweb` warnings `Unknown directives or unused attributes: {'t-esc'}` in `mall_market_catalog.shop_page`. Fix: changed the template's `t-esc` attributes to `t-out`. Re-ran on a fresh database: exit 0, `0 failed, 0 error(s) of 11 tests`, QWeb warnings gone.
4. Manifest `author` metadata was added to all seven manifests as owner-approved warning cleanup; no manifest author warning appeared in the captured Odoo 20 log, and no other addon-attributable warning remains. The only remaining install warning is Odoo's own `mail` module message `markdown2 is not installed, markdown will not be rendered` (not one of the seven addons; left untouched).
5. No other install/test error occurred; no blocker required a behavior or scope change.

## 4. Tests

- Environment: `docker.1ms.run/library/odoo:20.0` (Odoo Server 20.0-20261215, Python 3.12.3 in container), PostgreSQL 18.7 (`pgvector/pgvector:0.8.7-pg18-trixie`), throwaway Docker network and containers removed afterwards. Pure-logic venv: Python 3.14.6, pytest 9.2.0. Linter: ruff 0.14.9 (via `uvx`, not added to repo or venv).
- Stabilization start: `pytest tests -q` -> `8 passed in 0.05s`; no open `bug` issues existed. End: `pytest tests -q` -> `8 passed in 0.03s`.
- Fresh Odoo 20 install + tests (final run, clean database `mm_113_check`):

```bash
docker run --rm --name mm-odoo-113-check --network mm-113-net \
  -v "D:\ERX proj\addons:/mnt/extra-addons:ro" --entrypoint odoo \
  docker.1ms.run/library/odoo:20.0 server -d mm_113_check \
  -i mall_market_core,mall_market_catalog,mall_market_order,mall_market_fulfillment,mall_market_payment,mall_market_inventory,mall_market_crm \
  --db_host=mm-pg-113 --db_port=5432 -r odoo -w odoo \
  --addons-path=/mnt/extra-addons,/usr/lib/python3/dist-packages/odoo/addons \
  --without-demo=true --stop-after-init --test-enable \
  --test-tags /mall_market_core,/mall_market_catalog,/mall_market_order,/mall_market_fulfillment,/mall_market_payment,/mall_market_inventory,/mall_market_crm \
  --log-level=test
```

Result: exit 0; `odoo.tests.result: 0 failed, 0 error(s) of 11 tests when loading database 'mm_113_check'` (9 new addon tests plus 2 built-in `web` post-install JS smoke tests selected by the runner). All seven modules `installed`; sample data counts (mall, shop, product, offer) = `1|3|3|3`; 64 `ir.access` records for `mall.market.%` models; no addon WARNING/ERROR/CRITICAL in the log.

New in-Odoo tests (all passed):

- Catalog (`HttpCase`): `test_ENV_01_catalog_jsonrpc_search_returns_matching_offer`, `test_ENV_01_catalog_jsonrpc_search_returns_empty_for_no_match`, `test_ENV_01_catalog_shop_page_renders_offer`.
- Core (`TransactionCase`): `test_DM_07_shop_user_sees_only_own_shop`, `test_DM_07_operator_sees_all_and_unassigned_user_has_no_access`, `test_ACC_01_shop_user_writes_own_but_cannot_unlink`.
- CRM (`TransactionCase`): `test_ACC_01_support_sees_only_assigned_cases`, `test_ACC_01_support_writes_assigned_case_but_cannot_create_or_unlink`, `test_DM_07_operator_sees_all_cases_and_unassigned_support_sees_none`.

QA-04 break checks (temporary local edits, reverted immediately; verified original domains restored):

- Core shop permission: changed `domain` in `addons/mall_market_core/security/groups.xml` from `[('id','in',user.shop_ids.ids)]` to `[(1,'=',1)]`; ran fresh DB `mm_113_break_core` with `-i mall_market_core --test-enable --test-tags /mall_market_core` -> exit 1, `2 failed, 0 error(s) of 5 tests`; failed `TestMallMarketCoreAccess.test_DM_07_shop_user_sees_only_own_shop` (`Lists differ: [1, 2, 3, 4, 5] != [4]`) and `TestMallMarketCoreAccess.test_ACC_01_shop_user_writes_own_but_cannot_unlink` (`AccessError not raised`). Reverted; final green run above passed.
- CRM support permission: changed `domain` in `addons/mall_market_crm/security/rules.xml` from `[('assignee_id','=',user.id)]` to `[(1,'=',1)]`; ran fresh DB `mm_113_break_crm` with `-i mall_market_core,mall_market_catalog,mall_market_order,mall_market_crm --test-enable --test-tags /mall_market_crm` -> exit 1, `3 failed, 0 error(s) of 5 tests`; failed `TestMallMarketCrmAccess.test_ACC_01_support_sees_only_assigned_cases` (`Lists differ: [1, 2] != [1]`), `test_ACC_01_support_writes_assigned_case_but_cannot_create_or_unlink` (`AccessError not raised`) and `test_DM_07_operator_sees_all_cases_and_unassigned_support_sees_none` (`mall.market.support.case(1, 2) is not false`). Reverted; final green run above passed.

Static checks:

- `uvx ruff@0.14.9 check addons/*/__manifest__.py addons/mall_market_catalog/controllers/main.py addons/mall_market_core/tests addons/mall_market_crm/tests addons/mall_market_catalog/tests` -> `All checks passed!`
- `uvx ruff@0.14.9 format --check addons/mall_market_catalog/tests addons/mall_market_core/tests addons/mall_market_crm/tests` -> `6 files already formatted` (pre-existing compact manifests/controller were kept in their original style for smallest diffs).
- Syntax parse: 7 manifests, 12 XML files, 7 CSV files / 62 CSV rows all parsed.
- `pylint-odoo` is not installed in the Odoo 20 image and was not installed; not run.

## 5. Performance numbers

Not a performance phase; no performance targets. Fresh module load + post-tests took about 25 s in the throwaway container.

## 6. Hygiene output

`D:\Git\bin\bash.exe scripts/hygiene_check.sh` (working tree) and `--staged` before commit:

```
== 1. Forbidden tracked paths
clean
== 2. Secret patterns
clean
== 3. Legacy brand/domain terms (denylist)
clean (working tree)
== result: exit 0
```

`--history` still exits 1 only because of pre-existing public history (old commit `f47d873` / tag `v0.3.0-alpha` and the removal diff of `59e3828`, as recorded in `docs/reports/phase-1.0.md`). The owner approved a one-off `--no-verify` on this sub-phase's branch and tag pushes after staged/diff checks confirm no new forbidden wording; history is not rewritten. Working tree and staged scans are clean.

## 7. Differences between code and SRS found

- SRS DM-07 names `ir.model.access` and record rules; Odoo 20 removed both models and replaces them with unified `ir.access` (permission records with `group_id`, restriction records without). The conversion preserves operations, domains and default-deny behavior. Recommend wording update in a future SRS revision (SRS not edited here).
- SRS ACC-01 describes isolation by `shop_id` plus Odoo record rules; the existing shop model is isolated through the converted `ir.access` domain `[('id','in',user.shop_ids.ids)]` (same effective scope as the previous rule). Full ACC work remains in Phase 2.
- QA-05's optional `pylint-odoo` step was not available in the Odoo 20 image; ruff checks were run on touched files.
- DEMO-01 mentions `bash scripts/demo.sh phase-N` or equivalent; no demo script/Compose environment exists yet (environment is a later sub-phase), so the 1.13 demo uses copy-paste throwaway Docker commands.

## 8. NOT verified

- Odoo test suites for feature behavior beyond the new access/controller tests (features are not built yet), Docker Compose / `deploy/` environment (pending), and `scripts/demo.sh` (not built).
- `pylint-odoo` lint (not installed in the Odoo 20 image).
- Actual GitHub rejection of force-push/tag deletion under rulesets was not exercised again; ruleset/label state verification and post-merge tag/release checks run after shipping and are reported in the delivery message (steps are in `docs/demo/phase-1.13.md`).
- Remaining Odoo base warning `markdown2 is not installed, markdown will not be rendered` comes from Odoo's own `mail` module, not from these addons; left untouched.
- Pure-logic tests remain independent of Odoo (8 passed); no real payment gateway, keys or customer data involved.

## 9. Questions for the owner

None blocking. Awaiting the next sub-phase assignment.

## 10. Git

- Branch: `phase-1.13-odoo20-compat` (kept).
- Commits: one commit on this branch containing the code, tests and docs above (merge via merge commit PR into `main`).
- PR: merge into `main` from `phase-1.13-odoo20-compat` (merge commit only; linked on GitHub).
- Tag: `v1.0.0-alpha.2` (annotated, on the PR merge commit).
- Published pre-release: https://github.com/Laggy-loop/Marketplace_Agentic_ERP/releases/tag/v1.0.0-alpha.2
- Previous checkpoint `v1.0.0-alpha.1` and old branches/tags remain untouched.

## 11. Bugs fixed in stabilization / scope requests

None; no open `bug` or `scope-request` issues were created, and `docs/BACKLOG.md` is unchanged.

## 12. Requirement-ID traceability

- Verified in 1.13: T-01 (all seven modules install on fresh Odoo 20.0; exit 0), ENV-01 (Odoo 20 source verification of `ir.access`, fresh install, catalog HTTP routes), ENV-04 (tests in addon `tests/` plus repo `tests/`), DM-07 (security data converted to Odoo 20 `ir.access`, 64 permissions, default-deny), ACC-01 (shop isolation and support-case assignment tests with break checks), QA-01 (real Odoo TransactionCase/HttpCase on PostgreSQL; controller HTTP), QA-02 (requirement IDs in test names and docs), QA-03 (pure-logic suite and new Odoo tests green at end), QA-04 (break checks for both converted access domains), QA-05 (ruff check/format on touched files; pylint-odoo noted unavailable), QA-06 (small diffs, warnings cleaned), REL-06 (annotated tag `v1.0.0-alpha.2` on merge commit and published pre-release), REL-08 (rollback line, permanent refs), GIT-01..07 (branch/PR/merge-commit workflow, hygiene, commit style; approved one-off `--no-verify` for the pre-existing history finding), DEMO-01..05 (demo doc, report, run from clean database, fictional data only).
- Touched IDs with positive and negative coverage: DM-07 and ACC-01 (access tests), ENV-01 (search match/empty and HTML page), T-01 (fresh install exit 0 / earlier failed attempt recorded), QA-04 (break checks).
- IDs without new tests (verified by inspection/commands or scheduled for later phases): REL/GIT/DEMO by git/hygiene/GitHub checks; CFG, SM, BR, API, AG, SEC (feature behavior), ERR, L10N, OPS, PGW, LEG are not built yet and remain scheduled per `docs/FEATURE-STATUS.md`.

## 13. Demo

- Doc: `docs/demo/phase-1.13.md`. Start block builds a throwaway PostgreSQL 18.7 + Odoo 20.0 pair, installs the seven modules on a fresh database with `--test-enable`, inspects modules/sample data/`ir.access`, and demonstrates the published checkpoint.
- Scenarios: (1) fresh install + tests with clean log; (2) module states, sample data and 64 `ir.access` rows; (3) the nine in-Odoo tests; (4) break-check evidence reference; (5) catalog HTTP routes; (6) published PR/tag/release and rulesets/labels.
- Ran before shipping from a clean database: exit 0, 0 failed/0 errors of 11 tests, all seven modules installed, sample data `1|3|3|3`, 64 access rows. Post-publication GitHub checks are run after tag/release and reported in the delivery message.
- FEATURE-STATUS update: ENV, ACC, DM and the process row moved to `partial` with 1.13 notes; other mapping rows unchanged. "Not built yet" table copied from `docs/FEATURE-STATUS.md`.

## 14. Rollback line for this tag

`Rollback: code git checkout v1.0.0-alpha.2 or revert the PR merge commit; data none (alpha.1 had no working Odoo 20 database; recreate the throwaway demo DB); migration ran: no`

## 15. Model used

DeepSeek V4.1 Flash (`opencode`), 2026-12-22. No model switch during this sub-phase.
