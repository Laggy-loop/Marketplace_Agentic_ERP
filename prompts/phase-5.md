Phase 5 — Public readiness (start only after the owner approved the Phase 4 report).
Follow `prompts/_common.md`; stabilize Phases 1-4 first. The owner sends the sub-phases one at a time; the scope below is the whole phase.

Read: `AGENTS.md`, `docs/PRD.md`, `docs/SRS.md` sections 13, 16-20 and all earlier reports. Skills: `repo-hygiene`, `phase-report`, `git-workflow`.

Deliver: English `README.md` (problem, architecture, tested step-by-step install from a clean machine following only the README, demo walkthrough, explicit non-goals including the legal boundary in PRD section 10 and the payment gateway readiness statement), `LICENSE` (AGPL-3.0), final `CHANGELOG.md`, release notes for the Alpha 1.0 draft release (what changed, migration needed, rollback path).
Run `bash scripts/hygiene_check.sh --history`; every finding must be removed from tracked files. If history is not clean, STOP and report; the owner decides how to rewrite history.
The repository is already public: if history is not clean the owner decides how to proceed (history rewrite or fresh repository). Do not change repository settings or visibility. The owner marks the Alpha 1.0 release. Final: `docs/reports/phase-5.md`. Stop.
