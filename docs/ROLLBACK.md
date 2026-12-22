# Rollback procedure

Kept current by the agent (SRS REL-08). Every checkpoint is an annotated tag `vN.M.0-alpha.K` with a permanent published pre-release. Tags and releases are never deleted or moved.

## Return to any version (code)
1. `git fetch --tags`
2. Inspect: `git show <tag>`; run the demo of that tag in a separate checkout: `git worktree add ../mm-<tag> <tag>`.
3. To make `main` behave like an older version without rewriting history: `git revert -m 1 <merge-commit>` for the merge you want to undo (one pull request per revert), then a new PR. Do not reset or force push.

## Data
- Sample/demo data: re-seed with the demo script of that version.
- Databases that ran a migration: restore the backup taken before the upgrade, or run the documented downgrade step listed in that release note. A release note without a data rollback line is incomplete.

## Release note rollback line (required)
`Rollback: code <how>; data <backup/restore or re-seed>; migration ran: yes/no`

## Checkpoints
| Tag | Date | Merge commit / PR | Migration | Data | Rollback line |
|---|---|---|---|---|---|
| `v1.0.0-alpha.1` | 2026-12-22 | Phase 1.0 PR merge (`phase-1.0-delivery-pipeline`) | no | none (docs, scripts, config and docstrings only; no database or data changes) | `Rollback: code git checkout v1.0.0-alpha.1 or revert the PR #1 merge commit; data none (no schema or data changes, re-seed not needed); migration ran: no` |
| `v1.0.0-alpha.2` | 2026-12-22 | Phase 1.13 PR merge (`phase-1.13-odoo20-compat`) | no | none (security data/tests only; alpha.1 had no working Odoo 20 database; recreate throwaway demo DB) | `Rollback: code git checkout v1.0.0-alpha.2 or revert the PR merge commit; data none (alpha.1 had no working Odoo 20 database; recreate the throwaway demo DB); migration ran: no` |

## Rollbacks performed
| Date | From tag | To tag | Method | Result |
|---|---|---|---|---|
