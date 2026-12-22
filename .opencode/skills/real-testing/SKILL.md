---
name: real-testing
description: What counts as a real test in this project: real database, real HTTP, requirement-ID traceability, regression and break checks. Use when writing tests or claiming something works.
---
Rules are SRS section 19 (QA-*).
- Run on real PostgreSQL via Odoo `TransactionCase` / `HttpCase`. Call controllers over real HTTP (`url_open`). Do not mock the project's own models or services. Only time and external network may be faked.
- Name tests with the ID: `test_SM_02_requires_operator_approval`. Each touched ID gets a positive and a negative test (forbidden role, wrong state, wrong amount, replay).
- Money, access and approval rules also get a break check: temporarily break the rule, show the test fails, revert, record the evidence.
- Regression: the whole earlier suite must pass at the start and the end of every phase/sub-phase. Report counts of tests run/passed/failed. A run with zero tests executed is a failure.
- Also test: concurrency on reservation and settlement, idempotent replay (payment callback, approvals), permission isolation between shops.
- Frontend: DOM/accessibility-text assertions; no screenshot-only verification.
- Run the phase demo yourself from a clean database; it counts as a test (T-12).
- "It works" without a command and its output is not accepted. State what you did NOT verify.
