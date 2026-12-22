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

## Rollbacks performed
| Date | From tag | To tag | Method | Result |
|---|---|---|---|---|
