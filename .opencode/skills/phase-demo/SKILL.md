---
name: phase-demo
description: Build the runnable demo at the end of every sub-phase and triage the bugs the owner reports (BUG, NOT-YET, OUT-OF-SCOPE). Use before declaring a sub-phase done and whenever the owner reports a problem.
---
SRS section 21 (DEMO-*) and REL-09.
Demo: `docs/demo/phase-N.md` + one start command from a clean clone, fictional bilingual seed data, printed URLs and sample logins. Numbered scenarios: do this, expect that, covers IDs. Section "Not built yet": every missing feature with ID and planned phase, copied from `docs/FEATURE-STATUS.md`. Run it yourself from a clean database and record the result in the report; a failing scenario means not done.
Triage a report in this form:
- BUG: "Confirmed bug, violates <ID>. Issue #n. Fix in the next stabilization with a regression test."
- NOT-YET: "This is in scope as <ID> and is planned for phase N. It is not a bug and I will not build it early."
- OUT-OF-SCOPE: "Not in the SRS. Added to docs/BACKLOG.md and issue #n as scope-request."
If you cannot tell, ask the owner. Never reclassify silently. Update `docs/FEATURE-STATUS.md` at the end of every sub-phase.
