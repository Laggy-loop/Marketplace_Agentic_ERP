---
name: git-workflow
description: Branches, pull requests, issues, annotated version tags and draft releases through the GitHub CLI. Use when starting a sub-phase, finishing one, filing a bug, or creating a version.
---
Rules are SRS section 17 (GIT-*) and 16 (REL-06, REL-08). The repository is PUBLIC: run `bash scripts/hygiene_check.sh --history` before every push. Never: push directly to `main`, force push, delete or move branches/tags/releases, squash or rebase, use admin override, change repo settings or visibility, print or store a token. If `gh auth status` fails, stop and ask the owner to log in.
Start: `git switch -c phase-2.1-short-topic` (branch from up-to-date `main` or the approved base).
Commit: `type(scope): summary` + requirement IDs in the body; the hygiene hook runs.
Finish a sub-phase (tests green, report committed, hygiene clean):
```
git push origin phase-2.1-short-topic
gh pr create --base main --head phase-2.1-short-topic --title "..." --body-file docs/reports/phase-2.1.md
gh pr merge <number> --merge          # only when ALL gates are green; merge commit, no squash
git switch main && git pull --ff-only origin main
git tag -a v1.0.0-alpha.K -m "Phase 2.1: <summary>; tests <n> passed; hygiene clean" <merge-commit-sha>
git push origin v1.0.0-alpha.K
gh release create v1.0.0-alpha.K --prerelease --title "..." --notes-file docs/reports/phase-2.1.md   # notes include the Rollback line
```
`K` = next checkpoint number in the current release line; check `git tag --list "v1.0.0-alpha.*"` first and update `CHANGELOG.md` in the same PR.
Bug found: `gh issue create --label bug --label phase-N --title ... --body ...` (what, where, tag, how to reproduce). Scope idea: label `scope-request` and a line in `docs/BACKLOG.md`.
Gates before merge: full suite green, linters clean, hygiene clean, report and demo done, CHANGELOG and `docs/ROLLBACK.md` updated. After merging, keep the branch; never delete tags or releases (rollback points).
