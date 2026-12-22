# Common procedure for every sub-phase

Applies to every phase prompt. Source of truth: `docs/SRS.md` sections 16-21 (REL, GIT, TL, QA, PGW, DEMO). Skills: `phase-workflow`, `phase-demo`, `git-workflow`, `real-testing`, `clean-code`, `phase-report`, `repo-hygiene`.
The OWNER defines each sub-phase in a message (`prompts/subphase-template.md`). You never invent, reorder or start sub-phases yourself.

## A. Preflight
- `git status` clean; correct branch; `bash scripts/install-git-hooks.sh` has run (pre-commit and pre-push).
- `gh auth status` succeeds. If not, STOP and ask the owner to log in. Never ask for the token in chat.
- Docker services start. Read `AGENTS.md`, `docs/PRD.md`, the SRS sections the sub-phase needs, `docs/FEATURE-STATUS.md`, `docs/BACKLOG.md`, `docs/TOOLING.md` and the previous reports.
- The repository is PUBLIC. Anything you push is public immediately.

## B. Plan and ask (before any code)
Write `docs/plans/<sub-phase>.md`: goals as SRS IDs; your task breakdown; files; tests per ID; the demo you will deliver; tool candidates (TL-02, ask `scout` or the agency MCP); risks; what you will NOT do (scope-frozen items, later phases).
Ask ALL questions in ONE message: numbered, each with your proposed default and why it matters. If none, say so. WAIT for the owner's answers and OK, then update the plan.

## C. Stabilize (REL-04)
Run the entire earlier test suite (in-Odoo and pure-logic) and the previous demo. List open `bug` issues. For each bug that violates an already-delivered requirement: failing test first, smallest fix, keep the test. No new features, no refactors, no scope change. A bug whose fix needs a scope change: stop and ask. If the owner reported items you have not triaged yet, triage them now (REL-09).

## D. Build
Only the sub-phase the owner gave. Tests per `real-testing`, code per `clean-code`. Anything not in the SRS goes to `docs/BACKLOG.md` + a `scope-request` issue. A feature that IS in the SRS but belongs to a later phase is NOT-YET: do not build it; list it under "Not built yet". Stop and ask on ambiguity, conflicting documents, needed scope change, a tool install, or 3 failed attempts at the same error.

## E. Ship (skill git-workflow)
Gates, all green: full suite, linters on touched files, `bash scripts/hygiene_check.sh --history`, demo run from a clean database, report `docs/reports/phase-<N.S>.md`, `docs/FEATURE-STATUS.md`, `CHANGELOG.md`, `docs/ROLLBACK.md`.
Then: commit; push the branch; open the PR; merge it yourself with a merge commit; tag the merge commit `vN.M.0-alpha.K`; push the tag; create the published pre-release with the rollback line. Never push to `main` directly, never delete or move tags/releases.

## F. Demo and stop (skill phase-demo)
Deliver `docs/demo/phase-<N.S>.md` and the one-command start. Tell the owner how to run it and which scenarios to try. STOP. The owner tests, reports items, and sends the next sub-phase message.
