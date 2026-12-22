# Demo — Phase 1.0: Delivery pipeline

Version: `v1.0.0-alpha.1` (release line Alpha 1.0, checkpoint 1). Scope: GIT-01..07, REL-06, REL-08, DEMO-01..05. This checkpoint has no Odoo runtime, database seed or login; the demo verifies the repository delivery pipeline. Fictional bilingual sample data and Odoo logins arrive with the later Phase 1 sub-phases.

## One-command start

Public release page (published pre-release, notes with Rollback line):

```bash
gh release view v1.0.0-alpha.1 --repo Laggy-loop/Marketplace_Agentic_ERP
```

Then run scenarios 1-5 below from any clone of `https://github.com/Laggy-loop/Marketplace_Agentic_ERP.git` (the blocked-commit test additionally needs your local `private-refs/denylist.txt`, which is git-ignored and not in the public clone).

## Scenarios

### 1. Merged pull request (GIT-01, GIT-04)
Do:
```bash
gh pr list --repo Laggy-loop/Marketplace_Agentic_ERP --state merged \
  --head phase-1.0-delivery-pipeline \
  --json number,url,baseRefName,headRefName,mergedAt,mergeCommit
```
Expect: one MERGED PR from `phase-1.0-delivery-pipeline` into `main`; `mergeCommit.oid` is a merge commit (two parents), not a squash or rebase. The PR body is the 1.0 report and the branch was kept.

### 2. Annotated tag on the merge commit (REL-06, REL-08, GIT-04)
Do:
```bash
git fetch --tags
git cat-file -t v1.0.0-alpha.1
git rev-parse v1.0.0-alpha.1^{commit}
git show --no-patch v1.0.0-alpha.1
git log -1 --format='%P' v1.0.0-alpha.1^{commit}
```
Expect: type `tag` (annotated, not lightweight); target commit equals the PR `mergeCommit.oid`; two parent SHAs; tag message names Phase 1.0, the test/hook counts and hygiene clean.

### 3. Published pre-release with Rollback line (GIT-04, REL-08)
Do:
```bash
gh release view v1.0.0-alpha.1 --repo Laggy-loop/Marketplace_Agentic_ERP \
  --json name,url,isDraft,isPrerelease,body
```
Expect: `isDraft=false`, `isPrerelease=true`, URL `https://github.com/Laggy-loop/Marketplace_Agentic_ERP/releases/tag/v1.0.0-alpha.1`, and the body contains the report and a `Rollback:` line in this form:
```
Rollback: code git checkout v1.0.0-alpha.1 or revert the PR merge commit; data none (no schema or data changes, re-seed not needed); migration ran: no
```
The tag and release are permanent; never delete or move them.

### 4. Branch/tag protection rules and labels (GIT-02, GIT-03, GIT-05)
Do:
```bash
gh api repos/Laggy-loop/Marketplace_Agentic_ERP/rulesets \
  --jq '.[] | "\(.name) target=\(.target) enforcement=\(.enforcement)"'
gh label list --repo Laggy-loop/Marketplace_Agentic_ERP --limit 100 \
  --json name --jq '.[].name'
```
Expect: rulesets `mm-default-branch-protection` (target `branch`, enforcement `active`) and `mm-release-tags-immutable` (target `tag`, enforcement `active`); labels `bug`, `scope-request`, `phase-1`, `phase-2`, `phase-3`, `phase-4`, `phase-5`. In the GitHub UI: Settings -> Rules -> Rulesets, and Issues -> Labels. The default-branch ruleset forbids deletion and force push; the tag ruleset forbids deleting, moving or re-pointing `v*` tags. PR approvals are deliberately not required so the agent can merge its own PRs after all gates.

### 5. Blocked-commit hook test (GIT-06, GIT-07)
Run in your local clone that has `private-refs/denylist.txt` present, using Git Bash (on Windows the WSL `bash` stub cannot run the scripts; use `D:\Git\bin\bash.exe`):
```bash
bash scripts/install-git-hooks.sh
git switch -c hook-block-test
term=$(grep -v -E '^\s*(#|$)' private-refs/denylist.txt | head -n 1)
printf 'hook test: %s\n' "$term" > hook-test.tmp
git add hook-test.tmp
git commit -m "test: hook must block"; echo "exit=$?"
```
Expect: exit code `1`, output ends with `Commit blocked by hygiene check.`, and `git rev-parse --short HEAD` does not change — no commit was created. Clean up without pushing the throwaway branch:
```bash
git restore --staged hook-test.tmp 2>/dev/null || true
rm -f hook-test.tmp
git switch main
git branch -D hook-block-test
```
(The agent ran this test on a throwaway local branch before shipping: exit `1`, blocked message confirmed, branch never pushed.)

Known history exception: `pre-push` runs `hygiene_check.sh --history` and currently reports a pre-existing legacy wording in old public commit `f47d873` (tag `v0.3.0-alpha`) and in the removal diff of `59e3828`. The owner chose to keep the repo and old versions untouched and approved a one-off `--no-verify` push for this checkpoint; the specifically requested legacy term is absent from the working tree and history. See `docs/reports/phase-1.0.md` sections 3 and 6.

## Not built yet

Copied from `docs/FEATURE-STATUS.md` (all rows other than the 1.0 delivery pipeline):

| Requirement IDs | Feature | Planned phase |
|---|---|---|
| ENV-01..05 | Odoo 20 + Docker environment, reference commands | 1 |
| CFG-01..04 | Policy parameters and policy service | 2 |
| ACC-01..03 | Roles, isolation, dispatch/support limits | 2 (agent roles in 3) |
| SM-01..SM-12, SM-20..25 | Order and line state machine | 2 |
| DM-01..07 | Data model and per-module security | 1-3 (inventory 1.1) |
| BR-01..15 | Business rules | 2 |
| API-01..06 | Catalog REST API, shop pages, theming data | 2 |
| API-07..08 | React frontend demo and DOM-based verification | 4 |
| AG-01..AG-31 | Agent connector, tools, approval queue, audit, kill switch, sandbox, demo agents | 3 |
| SEC-01..03, SEC-06..07 | Least privilege, secrets, HTTPS in demo, support logging, personal data | 2-5 |
| SEC-04..05 | Customer login with simulated OTP | 3 |
| ERR-01..06 | Errors and edge cases | 2 |
| L10N-01..05 | Persian RTL, Jalali display, number format, bilingual sample data | 2 |
| OPS-01..03, OPS-05..06 | Single instance, cron jobs, notifications, logs | 2-3 |
| OPS-04 | Performance measurements | 4 |
| OPS-07 | Versioning, migrations, backups, release notes | 5 (rollback doc maintained from 1) |
| PGW-01..08 | Payment provider interface, simulated provider, callback, live lock, contract tests | 2 |
| REL, GIT, TL, QA, DEMO | Process requirements | partial in 1.0; rest later |
| LEG-01..04 | Legacy reference rules | 2-3 |

No live Odoo addon install, no demo database and no sample logins exist at 1.0; sub-phase 1.1 (read-only inventory), 1.2 (environment), 1.3 (install) and 1.4 (tests) follow before the Phase 1 demo `docs/demo/phase-1.md`.
