---
name: phase-report
description: End-of-phase reporting and testing discipline. Use at the end of every implementation phase.
---
Stop at the phase boundary. Never start the next phase. Write `docs/reports/phase-N.md` (and a shorter `docs/reports/phase-N.S.md` for each sub-phase) with these sections:
1. Summary (3-5 lines).
2. What changed: files and why, each tied to SRS IDs.
3. Errors hit and fixes (exact error, root cause, fix).
4. Tests: commands, counts run/passed/failed, in-Odoo and pure-logic separately. "It works" without tests is not accepted.
5. Performance numbers when the phase requires them (method + numbers).
6. Hygiene output (`scripts/hygiene_check.sh`, full text).
7. Differences between code and SRS you found (state names etc.). Do not fix silently.
8. NOT verified (be explicit).
9. Questions for the owner (explicit, numbered).
10. Git: branch, PR link, tag, draft release link.
11. Bugs fixed in stabilization (issue numbers) and scope requests added to `docs/BACKLOG.md`.
12. Requirement-ID traceability: IDs with tests and IDs without.
13. Demo: command, scenarios run, results, "not built yet" list; FEATURE-STATUS changes.
14. Rollback line for this tag.
15. Model used, and any model switch during the work.
Keep the report factual and short. No claims without evidence.
