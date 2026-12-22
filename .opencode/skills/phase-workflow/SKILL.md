---
name: phase-workflow
description: The fixed loop for every phase and sub-phase: preflight, plan and ask, stabilize, build, ship, report. Use at the start of every phase and before declaring any sub-phase done.
---
Read `prompts/_common.md`. Short form:
1. Preflight: clean `git status`, `gh auth status` ok, Docker services up, correct branch.
2. Plan and ask: the OWNER gives the sub-phase; never invent or reorder sub-phases. `docs/plans/<sub-phase>.md` = goals as SRS IDs, task breakdown, test list per ID, tool candidates (TL-02), risks, questions. Ask every question in ONE batch, each with your proposed default. Wait for the owner's OK. Do not code before it.
3. Stabilize (REL-04): run the full earlier suite; list open `bug` issues; fix those that violate delivered requirements, each with a regression test; no new features. A bug that needs a scope change: stop and ask.
4. Build one sub-phase at a time (tests first where practical). Anything outside the SRS goes to `docs/BACKLOG.md`, not into code.
5. Ship with skill `git-workflow` (merge, tag, pre-release), deliver the demo with skill `phase-demo`, report with skill `phase-report`.
6. Stop and wait for the owner's next sub-phase message.
If the session model changes (fallback), re-read the plan and last report and re-run the suite before continuing; note it in the report.
Stop and ask whenever: a requirement is ambiguous, two documents disagree, a fix would change scope, 3 attempts failed, or a tool/skill needs installing.
